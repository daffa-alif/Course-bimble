"""
Idempotent seed script for the Course app.

Run with:  python seed.py   (from the BACKEND/ directory)

- Creates the `course` database and all tables if they don't exist yet
  (same dynamic provisioning logic the API server runs on startup).
- Seeds education levels, subjects, courses, and sample multiple-choice
  questions covering SD/SMP/SMA-MA-SMK/UTBK Indonesian test prep.
- Seeds a demo user: daffa@gmail.com / 1234567890
- Seeds an admin user: admin@gmail.com / adminajah
- Seeds math learning content (grades 7-12) grounded in the official
  Kemdikbud "Buku Siswa" curriculum found under Downloads/Math.
- Seeds dummy CMS video entries (metadata only, no actual video files)
  and dummy course reviews.
- Safe to re-run: levels/subjects/courses/grades/topics are looked up by
  unique code before inserting, and their child content (questions,
  problems) is replaced fresh so the seeded content always matches what's
  defined below.
"""

import random
from datetime import datetime, timedelta, timezone

from app.database import Base, SessionLocal, engine, ensure_database_exists
from app import models  # noqa: F401 -- registers all models on Base.metadata
from app.models.book import Book
from app.models.book_install import BookInstall
from app.models.content_item import ContentItem
from app.models.course import Course
from app.models.education_level import EducationLevel
from app.models.math_grade import MathGrade
from app.models.math_problem import MathProblem
from app.models.math_topic import MathTopic
from app.models.question import Question
from app.models.quiz_answer import QuizAnswer
from app.models.quiz_attempt import QuizAttempt
from app.models.review import Review
from app.models.subject import Subject
from app.models.user import User
from app.security import hash_password


def Q(prompt, options, correct, explanation):
    return {"prompt": prompt, "options": options, "correct": correct, "explanation": explanation}


def C(title, description, questions):
    return {"title": title, "description": description, "questions": questions}


# ---------------------------------------------------------------------------
# Curriculum content
# ---------------------------------------------------------------------------

CURRICULUM = [
    {
        "level": {"code": "SD", "name": "SD", "order": 1,
                   "description": "Latihan soal untuk persiapan UAS siswa Sekolah Dasar."},
        "subjects": [
            {
                "code": "MTK", "name": "Matematika",
                "description": "Latihan berhitung dan konsep dasar matematika SD.",
                "courses": [
                    C("Operasi Hitung Bilangan Cacah", "Penjumlahan, pengurangan, perkalian, dan pembagian bilangan cacah.", [
                        Q("Hasil dari 248 + 356 - 129 adalah...", ["465", "475", "485", "495"], "B",
                          "248 + 356 = 604, kemudian 604 - 129 = 475."),
                        Q("Hasil dari 24 x 15 adalah...", ["320", "340", "360", "380"], "C",
                          "24 x 15 = 24 x 10 + 24 x 5 = 240 + 120 = 360."),
                        Q("144 : 12 = ...", ["10", "11", "12", "13"], "C",
                          "12 x 12 = 144, sehingga 144 : 12 = 12."),
                        Q("Bilangan yang tepat untuk melengkapi 7 x ... = 63 adalah...", ["7", "8", "9", "10"], "C",
                          "7 x 9 = 63."),
                        Q("Hasil dari 500 - (125 + 175) adalah...", ["150", "175", "200", "225"], "C",
                          "125 + 175 = 300, sehingga 500 - 300 = 200."),
                    ]),
                    C("Pecahan, Desimal, dan Persen Dasar", "Mengenal bentuk pecahan, desimal, dan persen serta operasinya.", [
                        Q("Bentuk desimal dari 3/4 adalah...", ["0,25", "0,5", "0,75", "0,8"], "C",
                          "3 dibagi 4 sama dengan 0,75."),
                        Q("1/2 + 1/4 = ...", ["1/4", "2/4", "3/4", "4/4"], "C",
                          "1/2 disamakan menjadi 2/4, lalu 2/4 + 1/4 = 3/4."),
                        Q("25% dari 200 adalah...", ["25", "50", "75", "100"], "B",
                          "25/100 x 200 = 50."),
                        Q("Pecahan 6/8 jika disederhanakan menjadi...", ["1/2", "2/3", "3/4", "4/5"], "C",
                          "6 dan 8 sama-sama dibagi 2, menjadi 3/4."),
                        Q("Urutan pecahan dari yang terkecil adalah...", ["1/4, 1/2, 3/4", "1/2, 1/4, 3/4", "3/4, 1/2, 1/4", "1/4, 3/4, 1/2"], "A",
                          "Semakin besar penyebut pada pembilang sama, semakin kecil nilai pecahannya: 1/4 < 1/2 < 3/4."),
                    ]),
                ],
            },
            {
                "code": "BIN", "name": "Bahasa Indonesia",
                "description": "Latihan membaca, kosakata, dan tata bahasa Indonesia tingkat SD.",
                "courses": [
                    C("Memahami Teks Bacaan dan Ide Pokok", "Menentukan ide pokok dan makna kata dalam sebuah paragraf.", [
                        Q("\"Hutan memiliki peran penting bagi kehidupan. Hutan menghasilkan oksigen, menyerap air hujan, dan menjadi tempat tinggal berbagai hewan. Jika hutan rusak, banyak makhluk hidup akan kehilangan tempat tinggal dan bencana seperti banjir dapat terjadi. Oleh karena itu, kita harus menjaga kelestarian hutan.\" Ide pokok paragraf tersebut adalah...",
                          ["Hutan menghasilkan oksigen", "Pentingnya menjaga kelestarian hutan", "Hewan tinggal di hutan", "Banjir disebabkan hutan rusak"], "B",
                          "Seluruh kalimat dalam paragraf mendukung gagasan utama tentang pentingnya menjaga kelestarian hutan."),
                        Q("Berdasarkan paragraf tersebut, akibat jika hutan rusak adalah...",
                          ["Udara menjadi lebih sejuk", "Hewan kehilangan tempat tinggal dan terjadi banjir", "Oksigen bertambah banyak", "Air hujan berkurang"], "B",
                          "Paragraf menyebutkan bahwa hutan yang rusak membuat makhluk hidup kehilangan tempat tinggal dan dapat menyebabkan banjir."),
                        Q("Sinonim kata \"kelestarian\" adalah...", ["kerusakan", "keberlanjutan", "kepunahan", "perubahan"], "B",
                          "\"Kelestarian\" berarti keadaan tetap terjaga atau berlanjut, sinonimnya \"keberlanjutan\"."),
                        Q("Kata \"kelestarian\" pada paragraf tersebut berkaitan dengan upaya...",
                          ["merusak hutan", "menjaga hutan agar tetap lestari", "menebang pohon", "membakar hutan"], "B",
                          "Kelestarian berkaitan dengan upaya menjaga sesuatu agar tetap terjaga, dalam hal ini hutan."),
                        Q("Antonim kata \"rusak\" adalah...", ["hancur", "utuh", "usang", "lapuk"], "B",
                          "Antonim atau lawan kata dari \"rusak\" adalah \"utuh\"."),
                    ]),
                    C("Kata Baku, Sinonim, dan Antonim", "Mengenal penulisan kata baku serta sinonim dan antonim.", [
                        Q("Kata baku yang tepat adalah...", ["apotik", "apotek", "aptoek", "apotheek"], "B",
                          "Bentuk baku sesuai KBBI adalah \"apotek\"."),
                        Q("Sinonim kata \"pintar\" adalah...", ["bodoh", "cerdas", "malas", "lambat"], "B",
                          "\"Cerdas\" memiliki makna yang sama dengan \"pintar\"."),
                        Q("Antonim kata \"besar\" adalah...", ["luas", "kecil", "tinggi", "panjang"], "B",
                          "Lawan kata dari \"besar\" adalah \"kecil\"."),
                        Q("Kata baku dari \"praktek\" adalah...", ["praktik", "praktek", "prsktik", "praktikk"], "A",
                          "Bentuk baku sesuai KBBI adalah \"praktik\"."),
                        Q("Kalimat yang menggunakan kata baku adalah...",
                          ["Ia pergi ke apotik", "Ia pergi ke apotek", "Ia pergi ke apotheek", "Ia pergi ke aphotek"], "B",
                          "\"Apotek\" merupakan bentuk baku, sedangkan pilihan lain tidak sesuai KBBI."),
                    ]),
                ],
            },
            {
                "code": "IPA", "name": "IPA",
                "description": "Latihan soal ilmu pengetahuan alam dasar untuk siswa SD.",
                "courses": [
                    C("Makhluk Hidup dan Lingkungannya", "Ciri-ciri makhluk hidup dan interaksinya dengan lingkungan.", [
                        Q("Hewan yang berkembang biak dengan cara bertelur disebut...", ["ovipar", "vivipar", "ovovivipar", "tunas"], "A",
                          "Hewan yang berkembang biak dengan bertelur disebut ovipar."),
                        Q("Proses tumbuhan hijau membuat makanan sendiri disebut...", ["respirasi", "fotosintesis", "transpirasi", "fermentasi"], "B",
                          "Tumbuhan hijau membuat makanannya sendiri melalui proses fotosintesis."),
                        Q("Contoh hewan herbivora adalah...", ["singa", "kambing", "harimau", "elang"], "B",
                          "Kambing adalah hewan pemakan tumbuhan (herbivora)."),
                        Q("Bagian tumbuhan yang berfungsi menyerap air dan mineral dari tanah adalah...", ["daun", "batang", "akar", "bunga"], "C",
                          "Akar berfungsi menyerap air dan mineral dari dalam tanah."),
                        Q("Hubungan antara kupu-kupu dan bunga yang saling menguntungkan disebut...", ["parasitisme", "mutualisme", "komensalisme", "kompetisi"], "B",
                          "Kedua pihak sama-sama diuntungkan (kupu-kupu mendapat nektar, bunga terbantu penyerbukannya), disebut mutualisme."),
                    ]),
                    C("Energi dan Perubahannya", "Sumber energi, perubahan bentuk energi, dan perpindahan panas.", [
                        Q("Sumber energi yang dapat diperbarui adalah...", ["batu bara", "minyak bumi", "matahari", "gas alam"], "C",
                          "Energi matahari termasuk sumber energi terbarukan karena tidak akan habis."),
                        Q("Perubahan energi pada setrika listrik adalah dari energi listrik menjadi energi...", ["gerak", "panas", "cahaya", "bunyi"], "B",
                          "Setrika listrik mengubah energi listrik menjadi energi panas."),
                        Q("Alat yang mengubah energi listrik menjadi energi gerak adalah...", ["kipas angin", "lampu", "setrika", "radio"], "A",
                          "Kipas angin mengubah energi listrik menjadi energi gerak (putaran kipas)."),
                        Q("Energi yang dihasilkan oleh benda yang bergerak disebut energi...", ["potensial", "kinetik", "kimia", "panas"], "B",
                          "Energi kinetik adalah energi yang dimiliki benda karena geraknya."),
                        Q("Proses perpindahan panas tanpa melalui zat perantara disebut...", ["konduksi", "konveksi", "radiasi", "induksi"], "C",
                          "Radiasi adalah perpindahan panas tanpa memerlukan zat perantara, contohnya panas matahari."),
                    ]),
                ],
            },
        ],
    },
    {
        "level": {"code": "SMP", "name": "SMP", "order": 2,
                   "description": "Latihan soal untuk persiapan UAS siswa Sekolah Menengah Pertama."},
        "subjects": [
            {
                "code": "MTK", "name": "Matematika",
                "description": "Latihan aljabar dan geometri dasar tingkat SMP.",
                "courses": [
                    C("Aljabar dan Persamaan Linear Satu Variabel", "Menyelesaikan bentuk aljabar dan persamaan linear satu variabel.", [
                        Q("Penyelesaian dari 2x + 5 = 17 adalah...", ["x = 5", "x = 6", "x = 7", "x = 8"], "B",
                          "2x = 17 - 5 = 12, sehingga x = 6."),
                        Q("Bentuk sederhana dari 3x + 2y - x + 5y adalah...", ["2x + 7y", "4x + 7y", "2x + 3y", "3x + 7y"], "A",
                          "3x - x = 2x dan 2y + 5y = 7y, sehingga hasilnya 2x + 7y."),
                        Q("Jika 3(x - 2) = 15, maka x = ...", ["5", "6", "7", "8"], "C",
                          "3x - 6 = 15, maka 3x = 21, sehingga x = 7."),
                        Q("Nilai x yang memenuhi (x/4) + 3 = 7 adalah...", ["12", "14", "16", "18"], "C",
                          "x/4 = 7 - 3 = 4, sehingga x = 16."),
                        Q("Hasil dari 5x - 3x + 2 untuk x = 4 adalah...", ["8", "10", "12", "14"], "B",
                          "5x - 3x + 2 = 2x + 2 = 2(4) + 2 = 10."),
                    ]),
                    C("Bangun Datar dan Bangun Ruang", "Menghitung luas, keliling, dan volume bangun datar dan ruang.", [
                        Q("Luas persegi panjang dengan panjang 12 cm dan lebar 7 cm adalah...", ["19 cm²", "70 cm²", "84 cm²", "96 cm²"], "C",
                          "Luas = panjang x lebar = 12 x 7 = 84 cm²."),
                        Q("Keliling lingkaran dengan jari-jari 7 cm (π = 22/7) adalah...", ["22 cm", "44 cm", "66 cm", "88 cm"], "B",
                          "Keliling = 2 x π x r = 2 x 22/7 x 7 = 44 cm."),
                        Q("Volume kubus dengan panjang rusuk 5 cm adalah...", ["25 cm³", "100 cm³", "125 cm³", "150 cm³"], "C",
                          "Volume kubus = rusuk³ = 5³ = 125 cm³."),
                        Q("Luas permukaan balok dengan p = 6 cm, l = 4 cm, t = 3 cm adalah...", ["72 cm²", "84 cm²", "96 cm²", "108 cm²"], "D",
                          "Luas permukaan balok = 2(pl + pt + lt) = 2(24 + 18 + 12) = 2 x 54 = 108 cm²."),
                        Q("Sebuah segitiga memiliki alas 10 cm dan tinggi 8 cm. Luasnya adalah...", ["18 cm²", "40 cm²", "80 cm²", "90 cm²"], "B",
                          "Luas segitiga = (alas x tinggi) / 2 = (10 x 8) / 2 = 40 cm²."),
                    ]),
                ],
            },
            {
                "code": "BIN", "name": "Bahasa Indonesia",
                "description": "Latihan teks eksposisi, majas, dan unsur intrinsik cerita tingkat SMP.",
                "courses": [
                    C("Teks Eksposisi dan Struktur Kalimat", "Mengenal struktur dan ciri kebahasaan teks eksposisi.", [
                        Q("Tujuan utama teks eksposisi adalah...",
                          ["menghibur pembaca", "menyampaikan informasi/pendapat disertai fakta", "menceritakan pengalaman pribadi", "menggambarkan suasana secara detail"], "B",
                          "Teks eksposisi bertujuan menyampaikan informasi atau pendapat yang didukung oleh fakta."),
                        Q("Struktur teks eksposisi yang tepat adalah...",
                          ["orientasi-komplikasi-resolusi", "tesis-argumentasi-penegasan ulang", "pembuka-isi-penutup surat", "abstrak-orientasi-krisis"], "B",
                          "Teks eksposisi tersusun atas tesis, argumentasi, dan penegasan ulang."),
                        Q("Kalimat fakta ditunjukkan oleh...",
                          ["Menurut saya, hari ini sangat panas", "Indonesia terdiri dari lebih dari 17.000 pulau", "Sepertinya akan turun hujan", "Saya rasa makanan ini enak"], "B",
                          "Kalimat fakta berisi kebenaran yang dapat dibuktikan, bukan pendapat pribadi."),
                        Q("Konjungsi yang menyatakan sebab akibat adalah...", ["dan", "tetapi", "sehingga", "atau"], "C",
                          "\"Sehingga\" digunakan untuk menghubungkan sebab dengan akibatnya."),
                        Q("Kalimat yang berpola Subjek-Predikat-Objek adalah...",
                          ["Adik bermain di taman", "Ibu memasak nasi goreng", "Kucing itu lucu sekali", "Di sekolah, kami belajar"], "B",
                          "\"Ibu (S) memasak (P) nasi goreng (O)\" adalah kalimat berpola S-P-O."),
                    ]),
                    C("Majas dan Unsur Intrinsik Cerita", "Mengenal jenis majas dan unsur pembangun cerita.", [
                        Q("\"Suaranya menggelegar bagai petir di siang bolong\" menggunakan majas...", ["metafora", "personifikasi", "hiperbola", "ironi"], "C",
                          "Ungkapan yang melebih-lebihkan suatu keadaan termasuk majas hiperbola."),
                        Q("\"Daun-daun menari ditiup angin\" menggunakan majas...", ["personifikasi", "simile", "hiperbola", "litotes"], "A",
                          "Memberi sifat manusia (menari) pada benda mati (daun) adalah majas personifikasi."),
                        Q("Unsur intrinsik yang menunjukkan tempat dan waktu terjadinya cerita disebut...", ["tema", "alur", "latar", "penokohan"], "C",
                          "Latar mencakup tempat, waktu, dan suasana terjadinya cerita."),
                        Q("Rangkaian peristiwa dalam sebuah cerita disebut...", ["tema", "alur", "sudut pandang", "amanat"], "B",
                          "Alur adalah rangkaian peristiwa yang membentuk jalannya cerita."),
                        Q("Pesan moral yang ingin disampaikan pengarang melalui cerita disebut...", ["tema", "alur", "latar", "amanat"], "D",
                          "Amanat adalah pesan moral yang ingin disampaikan pengarang kepada pembaca."),
                    ]),
                ],
            },
            {
                "code": "IPA", "name": "IPA",
                "description": "Latihan sistem organ manusia dan kimia dasar tingkat SMP.",
                "courses": [
                    C("Sistem Organ pada Manusia", "Fungsi organ pada sistem peredaran darah, pernapasan, pencernaan, dan ekskresi.", [
                        Q("Organ yang berfungsi memompa darah ke seluruh tubuh adalah...", ["paru-paru", "jantung", "hati", "ginjal"], "B",
                          "Jantung berfungsi memompa darah ke seluruh tubuh."),
                        Q("Proses pertukaran oksigen dan karbon dioksida terjadi di...", ["alveolus", "trakea", "bronkus", "laring"], "A",
                          "Pertukaran gas oksigen dan karbon dioksida terjadi di alveolus paru-paru."),
                        Q("Enzim yang berfungsi mengubah amilum menjadi glukosa dihasilkan oleh...", ["lambung", "usus besar", "kelenjar ludah", "hati"], "C",
                          "Kelenjar ludah menghasilkan enzim amilase/ptialin yang mengubah amilum menjadi glukosa."),
                        Q("Organ ekskresi yang menyaring darah dan menghasilkan urine adalah...", ["hati", "ginjal", "kulit", "paru-paru"], "B",
                          "Ginjal berfungsi menyaring darah dan menghasilkan urine."),
                        Q("Bagian otak yang mengatur keseimbangan tubuh adalah...", ["otak besar", "otak kecil", "sumsum lanjutan", "sumsum tulang belakang"], "B",
                          "Otak kecil (serebelum) berfungsi mengatur keseimbangan dan koordinasi gerak tubuh."),
                    ]),
                    C("Zat dan Perubahannya (Kimia Dasar)", "Wujud zat, campuran, dan perubahan kimia sederhana.", [
                        Q("Perubahan wujud dari cair menjadi gas disebut...", ["membeku", "menguap", "mengembun", "menyublim"], "B",
                          "Perubahan wujud cair menjadi gas disebut menguap."),
                        Q("Campuran homogen antara dua zat atau lebih disebut...", ["suspensi", "koloid", "larutan", "emulsi"], "C",
                          "Campuran homogen yang partikelnya tidak dapat dibedakan disebut larutan."),
                        Q("Contoh perubahan kimia adalah...", ["es mencair", "kayu dibakar menjadi arang", "air menguap", "gula larut dalam air"], "B",
                          "Pembakaran kayu menghasilkan zat baru (arang) sehingga termasuk perubahan kimia."),
                        Q("Zat yang memiliki pH kurang dari 7 bersifat...", ["asam", "basa", "netral", "garam"], "A",
                          "Zat dengan pH kurang dari 7 bersifat asam."),
                        Q("Unsur yang memiliki lambang kimia \"O\" adalah...", ["Oksigen", "Emas", "Perak", "Osmium"], "A",
                          "Lambang kimia \"O\" digunakan untuk unsur Oksigen."),
                    ]),
                ],
            },
            {
                "code": "BIG", "name": "Bahasa Inggris",
                "description": "Latihan tata bahasa dan pemahaman bacaan bahasa Inggris tingkat SMP.",
                "courses": [
                    C("Simple Present & Past Tense", "Latihan penggunaan simple present dan simple past tense.", [
                        Q("She ___ to school every day.", ["go", "goes", "going", "gone"], "B",
                          "Subjek tunggal (she) pada simple present menggunakan kata kerja + s/es: \"goes\"."),
                        Q("They ___ football yesterday.", ["play", "plays", "played", "playing"], "C",
                          "Kata keterangan \"yesterday\" menandakan simple past tense: \"played\"."),
                        Q("Choose the correct simple past form of \"eat\".", ["eated", "ate", "eaten", "eating"], "B",
                          "Bentuk lampau (past tense) dari \"eat\" adalah \"ate\"."),
                        Q("My father ___ coffee every morning.", ["drink", "drinks", "drank", "drinking"], "B",
                          "Subjek tunggal (my father) pada simple present menggunakan \"drinks\"."),
                        Q("We ___ our homework last night.", ["finish", "finishes", "finished", "finishing"], "C",
                          "\"Last night\" menandakan simple past tense: \"finished\"."),
                    ]),
                    C("Reading Comprehension: Descriptive Text", "Latihan memahami teks deskriptif berbahasa Inggris.", [
                        Q("\"My favorite animal is the elephant. Elephants are the largest land animals. They have big ears, a long trunk, and grey skin. Elephants use their trunks to drink water, eat food, and even take a bath. They live in groups called herds and are known for their intelligence and strong memory.\" What is the passage mainly about?",
                          ["How elephants drink water", "The description of elephants", "The life of herds", "The intelligence test of animals"], "B",
                          "Teks tersebut secara umum mendeskripsikan ciri-ciri dan kebiasaan gajah."),
                        Q("According to the text, elephants use their trunks for...",
                          ["running", "drinking, eating, and bathing", "flying", "sleeping"], "B",
                          "Teks menyebutkan gajah menggunakan belalainya untuk minum, makan, dan mandi."),
                        Q("The word \"herds\" in the text refers to...", ["a group of elephants", "a single elephant", "baby elephants", "elephant food"], "A",
                          "\"Herds\" berarti kelompok/kawanan, dalam konteks ini kelompok gajah."),
                        Q("Elephants are known for...", ["being lazy", "being fast runners", "intelligence and strong memory", "being colorful"], "C",
                          "Teks menyebutkan gajah dikenal karena kecerdasan dan daya ingatnya yang kuat."),
                        Q("What color is an elephant's skin according to the text?", ["Brown", "Grey", "Black", "White"], "B",
                          "Teks menyebutkan gajah memiliki kulit berwarna abu-abu (grey)."),
                    ]),
                ],
            },
        ],
    },
    {
        "level": {"code": "SMA", "name": "SMA/MA/SMK", "order": 3,
                   "description": "Latihan soal untuk persiapan UAS siswa SMA/MA/SMK."},
        "subjects": [
            {
                "code": "MTK", "name": "Matematika",
                "description": "Latihan fungsi kuadrat dan trigonometri tingkat SMA.",
                "courses": [
                    C("Fungsi & Persamaan Kuadrat", "Akar persamaan, diskriminan, dan nilai ekstrem fungsi kuadrat.", [
                        Q("Akar-akar dari x² - 5x + 6 = 0 adalah...", ["1 dan 6", "2 dan 3", "-2 dan -3", "1 dan 5"], "B",
                          "x² - 5x + 6 = (x - 2)(x - 3), sehingga akar-akarnya 2 dan 3."),
                        Q("Diskriminan dari persamaan x² + 4x + 4 = 0 adalah...", ["0", "4", "8", "16"], "A",
                          "D = b² - 4ac = 16 - 4(1)(4) = 0."),
                        Q("Nilai minimum dari fungsi f(x) = x² - 4x + 3 adalah...", ["-1", "0", "1", "3"], "A",
                          "Titik puncak di x = -b/2a = 2, f(2) = 4 - 8 + 3 = -1."),
                        Q("Jika f(x) = 2x + 3, maka f(5) = ...", ["10", "11", "13", "15"], "C",
                          "f(5) = 2(5) + 3 = 13."),
                        Q("Titik potong grafik y = x² - 9 dengan sumbu x adalah...", ["(3,0) dan (-3,0)", "(9,0) dan (-9,0)", "(0,3) dan (0,-3)", "(0,9) dan (0,-9)"], "A",
                          "x² - 9 = 0 -> x² = 9 -> x = ±3, sehingga titik potongnya (3,0) dan (-3,0)."),
                    ]),
                    C("Trigonometri Dasar", "Nilai perbandingan trigonometri sudut istimewa.", [
                        Q("Nilai dari sin 30° adalah...", ["1/2", "√2/2", "√3/2", "1"], "A", "sin 30° = 1/2, nilai sudut istimewa."),
                        Q("Nilai dari cos 60° adalah...", ["1/2", "√2/2", "√3/2", "0"], "A", "cos 60° = 1/2, nilai sudut istimewa."),
                        Q("Nilai dari tan 45° adalah...", ["0", "1/2", "1", "√3"], "C", "tan 45° = 1, nilai sudut istimewa."),
                        Q("Jika sin θ = 3/5 pada segitiga siku-siku, maka cos θ = ...", ["3/5", "4/5", "5/3", "5/4"], "B",
                          "Menggunakan segitiga 3-4-5 (Pythagoras): sisi lainnya 4, sehingga cos θ = 4/5."),
                        Q("Nilai dari sin²30° + cos²30° adalah...", ["0", "1/2", "1", "2"], "C",
                          "Berdasarkan identitas trigonometri dasar, sin²θ + cos²θ = 1 untuk semua θ."),
                    ]),
                ],
            },
            {
                "code": "BIN", "name": "Bahasa Indonesia",
                "description": "Latihan teks argumentasi, karya ilmiah, dan puisi tingkat SMA.",
                "courses": [
                    C("Teks Argumentasi dan Karya Ilmiah", "Struktur karya ilmiah dan ciri kalimat argumentasi.", [
                        Q("Tujuan teks argumentasi adalah...",
                          ["menceritakan kisah", "meyakinkan pembaca dengan alasan dan bukti", "menghibur pembaca", "memberi petunjuk langkah"], "B",
                          "Teks argumentasi bertujuan meyakinkan pembaca melalui alasan logis dan bukti yang kuat."),
                        Q("Bagian karya ilmiah yang berisi rumusan masalah dan tujuan penelitian disebut...",
                          ["pendahuluan", "kajian pustaka", "metodologi", "kesimpulan"], "A",
                          "Rumusan masalah dan tujuan penelitian dituliskan pada bagian pendahuluan."),
                        Q("Kalimat opini ditunjukkan oleh...",
                          ["Air mendidih pada suhu 100°C", "Menurut saya, pendidikan daring kurang efektif", "Indonesia beribu kota di Jakarta", "Satu tahun terdiri dari 12 bulan"], "B",
                          "Kalimat yang mengandung pendapat pribadi (\"menurut saya\") termasuk kalimat opini."),
                        Q("Daftar pustaka disusun berdasarkan urutan...", ["tahun terbit", "abjad nama pengarang", "judul buku", "jumlah halaman"], "B",
                          "Daftar pustaka disusun berdasarkan abjad nama belakang pengarang."),
                        Q("Paragraf yang berisi kesimpulan dan saran dalam karya ilmiah disebut...", ["pendahuluan", "isi", "penutup", "abstrak"], "C",
                          "Kesimpulan dan saran dituliskan pada bagian penutup karya ilmiah."),
                    ]),
                    C("Puisi dan Unsur Kebahasaan", "Unsur pembangun puisi seperti diksi, rima, dan majas.", [
                        Q("Rima akhir yang sama pada setiap baris puisi disebut...", ["irama", "rima", "tipografi", "diksi"], "B",
                          "Persamaan bunyi pada akhir baris puisi disebut rima."),
                        Q("Pemilihan kata yang tepat dan indah dalam puisi disebut...", ["diksi", "rima", "amanat", "tema"], "A",
                          "Diksi adalah pemilihan kata yang cermat dan indah dalam sebuah puisi."),
                        Q("Majas yang membandingkan dua hal secara langsung menggunakan kata \"bagai\" atau \"seperti\" disebut...",
                          ["metafora", "simile", "personifikasi", "hiperbola"], "B",
                          "Perbandingan eksplisit menggunakan kata pembanding disebut majas simile."),
                        Q("Bentuk visual atau tata wajah puisi disebut...", ["tipografi", "rima", "citraan", "diksi"], "A",
                          "Tipografi adalah bentuk visual atau tata letak penulisan puisi."),
                        Q("Pesan yang ingin disampaikan penyair melalui puisinya disebut...", ["tema", "amanat", "citraan", "rima"], "B",
                          "Amanat adalah pesan yang ingin disampaikan penyair kepada pembaca."),
                    ]),
                ],
            },
            {
                "code": "BIG", "name": "Bahasa Inggris",
                "description": "Latihan reading dan grammar tingkat SMA.",
                "courses": [
                    C("Reading: Narrative & Recount Text", "Memahami teks recount berdasarkan pengalaman pribadi.", [
                        Q("\"Last summer, my family and I went to Bali for a vacation. We visited many beautiful beaches and tasted delicious local food. On the third day, we went snorkeling and saw colorful fish. It was an unforgettable experience, and we hope to go back again someday.\" What type of text is this?",
                          ["Narrative text", "Recount text", "Descriptive text", "Procedure text"], "B",
                          "Teks menceritakan pengalaman pribadi secara kronologis, ciri khas recount text."),
                        Q("Where did the family go for vacation?", ["Lombok", "Bali", "Jakarta", "Yogyakarta"], "B",
                          "Teks menyebutkan keluarga tersebut pergi berlibur ke Bali."),
                        Q("What did they do on the third day?", ["Went shopping", "Went snorkeling", "Went hiking", "Went fishing"], "B",
                          "Pada hari ketiga, mereka pergi snorkeling dan melihat ikan berwarna-warni."),
                        Q("The word \"unforgettable\" in the text means...", ["easy to forget", "impossible to remember", "memorable", "boring"], "C",
                          "\"Unforgettable\" berarti sesuatu yang berkesan dan sulit dilupakan, sinonimnya \"memorable\"."),
                        Q("What is the writer's hope at the end of the text?", ["To never go back", "To visit a new place", "To go back to Bali again", "To move to Bali"], "C",
                          "Teks menyebutkan mereka berharap dapat kembali ke Bali suatu saat nanti."),
                    ]),
                    C("Grammar: Tenses & Conditional Sentences", "Latihan penggunaan tenses lanjutan dan kalimat pengandaian.", [
                        Q("If it rains tomorrow, I ___ at home.", ["stay", "will stay", "stayed", "staying"], "B",
                          "Conditional type 1 (kemungkinan nyata di masa depan) menggunakan \"will + verb\"."),
                        Q("If I ___ rich, I would travel the world.", ["am", "was", "were", "be"], "C",
                          "Conditional type 2 (pengandaian tidak nyata) menggunakan \"were\" untuk semua subjek."),
                        Q("By next year, she ___ from university.", ["will graduate", "will have graduated", "graduates", "graduated"], "B",
                          "\"By next year\" menandakan future perfect tense: \"will have graduated\"."),
                        Q("She has ___ her homework already.", ["finish", "finished", "finishing", "finishes"], "B",
                          "Present perfect tense menggunakan \"has/have + past participle\": \"finished\"."),
                        Q("While I ___ dinner, the phone rang.", ["cook", "cooked", "was cooking", "have cooked"], "C",
                          "Past continuous digunakan untuk kejadian yang sedang berlangsung ketika kejadian lain (past simple) terjadi."),
                    ]),
                ],
            },
            {
                "code": "FIS", "name": "Fisika",
                "description": "Latihan mekanika dan usaha-energi tingkat SMA.",
                "courses": [
                    C("Gerak Lurus dan Hukum Newton", "Konsep gerak lurus beraturan dan hukum-hukum Newton.", [
                        Q("Benda bermassa 2 kg dikenai gaya resultan 10 N. Percepatannya adalah...", ["2 m/s²", "5 m/s²", "10 m/s²", "20 m/s²"], "B",
                          "Berdasarkan Hukum II Newton, a = F/m = 10/2 = 5 m/s²."),
                        Q("Sebuah mobil bergerak dengan kecepatan tetap 20 m/s selama 5 sekon. Jarak yang ditempuh adalah...", ["25 m", "50 m", "100 m", "200 m"], "C",
                          "Jarak = kecepatan x waktu = 20 x 5 = 100 m."),
                        Q("Hukum I Newton disebut juga hukum...", ["aksi-reaksi", "kelembaman", "gravitasi", "percepatan"], "B",
                          "Hukum I Newton menyatakan sifat kelembaman (inersia) suatu benda."),
                        Q("Benda jatuh bebas dari ketinggian tanpa kecepatan awal termasuk gerak...", ["GLB", "GLBB dipercepat", "GLBB diperlambat", "gerak melingkar"], "B",
                          "Benda jatuh bebas mengalami percepatan gravitasi sehingga kecepatannya terus bertambah (GLBB dipercepat)."),
                        Q("Pasangan gaya aksi-reaksi terjadi sesuai hukum Newton ke...", ["I", "II", "III", "IV"], "C",
                          "Hukum III Newton menjelaskan pasangan gaya aksi-reaksi."),
                    ]),
                    C("Usaha, Energi, dan Momentum", "Konsep usaha, energi kinetik, dan momentum benda.", [
                        Q("Usaha yang dilakukan oleh gaya 20 N yang memindahkan benda sejauh 5 m searah gaya adalah...", ["25 J", "50 J", "100 J", "150 J"], "C",
                          "W = F x s = 20 x 5 = 100 Joule."),
                        Q("Energi kinetik benda bermassa 4 kg yang bergerak dengan kecepatan 5 m/s adalah...", ["20 J", "50 J", "100 J", "200 J"], "B",
                          "Ek = 1/2 x m x v² = 1/2 x 4 x 25 = 50 Joule."),
                        Q("Momentum benda bermassa 3 kg yang bergerak dengan kecepatan 4 m/s adalah...", ["7 kg.m/s", "12 kg.m/s", "24 kg.m/s", "48 kg.m/s"], "B",
                          "p = m x v = 3 x 4 = 12 kg.m/s."),
                        Q("Satuan energi dalam SI adalah...", ["Newton", "Watt", "Joule", "Pascal"], "C",
                          "Satuan energi dalam Sistem Internasional adalah Joule."),
                        Q("Hukum kekekalan energi menyatakan bahwa energi...",
                          ["dapat diciptakan", "dapat dimusnahkan", "tidak dapat diciptakan atau dimusnahkan, hanya berubah bentuk", "selalu bertambah"], "C",
                          "Hukum kekekalan energi menyatakan energi total selalu tetap, hanya dapat berubah bentuk."),
                    ]),
                ],
            },
            {
                "code": "KIM", "name": "Kimia",
                "description": "Latihan struktur atom dan reaksi kimia dasar tingkat SMA.",
                "courses": [
                    C("Struktur Atom dan Sistem Periodik", "Partikel penyusun atom dan sifat unsur dalam tabel periodik.", [
                        Q("Partikel penyusun atom yang bermuatan positif adalah...", ["elektron", "proton", "neutron", "positron"], "B",
                          "Proton adalah partikel penyusun atom yang bermuatan positif."),
                        Q("Nomor atom menunjukkan jumlah...", ["neutron", "proton", "elektron dan neutron", "massa atom"], "B",
                          "Nomor atom sama dengan jumlah proton dalam inti atom."),
                        Q("Unsur-unsur dalam satu golongan pada tabel periodik memiliki kesamaan dalam...",
                          ["jumlah neutron", "jumlah elektron valensi", "nomor massa", "jumlah kulit atom"], "B",
                          "Unsur dalam satu golongan memiliki jumlah elektron valensi yang sama."),
                        Q("Konfigurasi elektron dari atom dengan nomor atom 11 (Natrium) adalah...", ["2,8,1", "2,8,2", "2,7,2", "2,8,8"], "A",
                          "Natrium (Na) dengan nomor atom 11 memiliki konfigurasi elektron 2, 8, 1."),
                        Q("Unsur golongan VIIIA disebut juga golongan...", ["alkali", "alkali tanah", "halogen", "gas mulia"], "D",
                          "Golongan VIIIA pada tabel periodik disebut golongan gas mulia."),
                    ]),
                    C("Reaksi Kimia dan Stoikiometri Dasar", "Hukum kekekalan massa, penyetaraan reaksi, dan konsep mol.", [
                        Q("Dalam reaksi kimia, jumlah massa zat sebelum dan sesudah reaksi adalah...", ["bertambah", "berkurang", "tetap", "tidak menentu"], "C",
                          "Sesuai hukum kekekalan massa Lavoisier, massa zat sebelum dan sesudah reaksi selalu tetap."),
                        Q("Koefisien reaksi yang setara untuk reaksi H2 + O2 -> H2O adalah...",
                          ["H2 + O2 -> H2O", "2H2 + O2 -> 2H2O", "H2 + 2O2 -> H2O", "2H2 + 2O2 -> 2H2O"], "B",
                          "Persamaan setara: 2H2 + O2 -> 2H2O, agar jumlah atom H dan O sama di kedua ruas."),
                        Q("Mol adalah satuan yang menyatakan jumlah...", ["massa zat", "partikel zat", "volume zat", "suhu zat"], "B",
                          "Mol adalah satuan jumlah partikel (atom, molekul, atau ion) suatu zat."),
                        Q("1 mol suatu zat mengandung partikel sebanyak bilangan Avogadro, yaitu...",
                          ["6,02 x 10^23", "3,14 x 10^23", "6,02 x 10^20", "1,6 x 10^23"], "A",
                          "Bilangan Avogadro adalah 6,02 x 10^23 partikel per mol."),
                        Q("Reaksi antara asam dan basa menghasilkan...", ["gas dan air", "garam dan air", "endapan dan gas", "logam dan air"], "B",
                          "Reaksi asam dengan basa (reaksi netralisasi) menghasilkan garam dan air."),
                    ]),
                ],
            },
            {
                "code": "BIO", "name": "Biologi",
                "description": "Latihan sel, jaringan, dan ekosistem tingkat SMA.",
                "courses": [
                    C("Sel dan Struktur Jaringan", "Organel sel dan jaringan pada tumbuhan.", [
                        Q("Organel sel yang berfungsi sebagai penghasil energi adalah...", ["nukleus", "mitokondria", "ribosom", "lisosom"], "B",
                          "Mitokondria berfungsi sebagai tempat respirasi sel penghasil energi (ATP)."),
                        Q("Bagian sel yang mengatur keluar masuknya zat disebut...", ["dinding sel", "membran sel", "sitoplasma", "nukleus"], "B",
                          "Membran sel bersifat selektif permeabel dan mengatur keluar masuknya zat."),
                        Q("Jaringan pada tumbuhan yang berfungsi mengangkut air dan mineral dari akar ke daun adalah...",
                          ["floem", "xilem", "epidermis", "parenkim"], "B",
                          "Xilem mengangkut air dan mineral dari akar menuju daun."),
                        Q("Organel yang hanya dimiliki oleh sel tumbuhan adalah...", ["mitokondria", "ribosom", "kloroplas", "nukleus"], "C",
                          "Kloroplas adalah organel fotosintesis yang hanya dimiliki sel tumbuhan."),
                        Q("Proses pembelahan sel untuk pertumbuhan dan perbaikan jaringan disebut...",
                          ["meiosis", "mitosis", "fertilisasi", "fragmentasi"], "B",
                          "Mitosis adalah pembelahan sel untuk pertumbuhan dan perbaikan jaringan tubuh."),
                    ]),
                    C("Ekosistem dan Interaksi Makhluk Hidup", "Komponen ekosistem dan pola interaksi antar makhluk hidup.", [
                        Q("Organisme yang mampu membuat makanan sendiri disebut...", ["konsumen", "produsen", "dekomposer", "predator"], "B",
                          "Produsen adalah organisme yang mampu membuat makanannya sendiri melalui fotosintesis."),
                        Q("Hubungan antara benalu dan pohon inangnya disebut...", ["mutualisme", "komensalisme", "parasitisme", "netralisme"], "C",
                          "Benalu merugikan pohon inangnya sehingga hubungannya disebut parasitisme."),
                        Q("Urutan makan dan dimakan dalam suatu ekosistem disebut...", ["rantai makanan", "jaring laba-laba", "piramida energi", "simbiosis"], "A",
                          "Rantai makanan adalah urutan proses makan dan dimakan antarorganisme."),
                        Q("Organisme yang menguraikan sisa makhluk hidup disebut...", ["produsen", "konsumen", "dekomposer", "predator"], "C",
                          "Dekomposer (pengurai) menguraikan sisa-sisa makhluk hidup menjadi zat sederhana."),
                        Q("Semua populasi makhluk hidup yang berinteraksi di suatu daerah disebut...", ["populasi", "komunitas", "individu", "bioma"], "B",
                          "Komunitas adalah kumpulan berbagai populasi yang saling berinteraksi di suatu daerah."),
                    ]),
                ],
            },
        ],
    },
    {
        "level": {"code": "UTBK", "name": "UTBK", "order": 4,
                   "description": "Latihan subtes UTBK untuk persiapan masuk perguruan tinggi."},
        "subjects": [
            {
                "code": "PU", "name": "Penalaran Umum",
                "description": "Latihan penalaran logis, analitis, dan kuantitatif.",
                "courses": [
                    C("Latihan Penalaran Umum", "Soal logika, deret, dan analogi bergaya UTBK.", [
                        Q("Semua siswa yang rajin belajar lulus ujian. Sebagian siswa kelas XII rajin belajar. Simpulan yang tepat adalah...",
                          ["Semua siswa kelas XII lulus ujian", "Sebagian siswa kelas XII lulus ujian", "Semua siswa kelas XII rajin belajar", "Tidak ada siswa kelas XII yang lulus ujian", "Semua siswa yang lulus ujian rajin belajar"], "B",
                          "Karena sebagian siswa XII rajin belajar, dan semua yang rajin belajar lulus, maka simpulan valid hanya \"sebagian siswa XII lulus ujian\"."),
                        Q("Perhatikan deret berikut: 2, 6, 12, 20, 30, ... Angka selanjutnya adalah...",
                          ["36", "40", "42", "44", "48"], "C",
                          "Selisih antar suku bertambah 2 setiap kali (4, 6, 8, 10, 12), sehingga suku berikutnya 30 + 12 = 42."),
                        Q("DOKTER : PASIEN = GURU : ...", ["Sekolah", "Buku", "Murid", "Kelas", "Papan tulis"], "C",
                          "Dokter merawat pasien, sebagaimana guru mengajar murid — hubungan pemberi dan penerima layanan."),
                        Q("Jika hari hujan, maka jalan basah. Jalan tidak basah. Simpulan yang tepat adalah...",
                          ["Hari hujan", "Hari tidak hujan", "Jalan basah", "Tidak dapat disimpulkan", "Hari akan hujan"], "B",
                          "Menggunakan modus tollens: karena akibat (jalan basah) tidak terjadi, maka sebabnya (hari hujan) juga tidak terjadi."),
                        Q("Perhatikan deret huruf berikut: A, C, F, J, O, ... Huruf selanjutnya adalah...",
                          ["S", "T", "U", "V", "W"], "C",
                          "Selisih posisi huruf bertambah 1 setiap kali (+2, +3, +4, +5, +6): O (posisi 15) + 6 = posisi 21 = U."),
                    ]),
                ],
            },
            {
                "code": "LBI", "name": "Literasi Bahasa Indonesia",
                "description": "Latihan pemahaman bacaan dan literasi Bahasa Indonesia gaya UTBK.",
                "courses": [
                    C("Latihan Literasi Bahasa Indonesia", "Soal pemahaman bacaan berbahasa Indonesia bergaya UTBK.", [
                        Q("\"Penggunaan plastik sekali pakai telah menjadi masalah lingkungan yang serius di berbagai negara, termasuk Indonesia. Sampah plastik yang sulit terurai mencemari lautan dan mengancam kehidupan biota laut. Beberapa daerah telah menerapkan kebijakan pelarangan kantong plastik di pusat perbelanjaan sebagai upaya mengurangi dampak buruk tersebut. Meskipun demikian, kesadaran masyarakat untuk mengurangi penggunaan plastik masih perlu terus ditingkatkan.\" Gagasan utama paragraf tersebut adalah...",
                          ["Kebijakan pelarangan kantong plastik", "Masalah sampah plastik sekali pakai dan upaya mengatasinya", "Biota laut yang terancam punah", "Kesadaran masyarakat Indonesia", "Pusat perbelanjaan di Indonesia"], "B",
                          "Seluruh kalimat mendukung gagasan utama tentang masalah sampah plastik dan upaya mengatasinya."),
                        Q("Kata \"biota\" pada teks tersebut memiliki makna...",
                          ["tumbuhan darat", "makhluk hidup di suatu lingkungan", "bahan kimia", "jenis plastik", "limbah industri"], "B",
                          "\"Biota\" merujuk pada keseluruhan makhluk hidup (flora dan fauna) di suatu lingkungan, dalam konteks ini lautan."),
                        Q("Berdasarkan teks, upaya yang telah dilakukan untuk mengurangi dampak sampah plastik adalah...",
                          ["Mendaur ulang seluruh plastik", "Melarang produksi plastik", "Melarang kantong plastik di pusat perbelanjaan", "Membakar sampah plastik", "Mengekspor sampah plastik"], "C",
                          "Teks menyebutkan beberapa daerah telah menerapkan kebijakan pelarangan kantong plastik di pusat perbelanjaan."),
                        Q("Simpulan yang tepat berdasarkan paragraf tersebut adalah...",
                          ["Masalah plastik sudah sepenuhnya teratasi", "Kesadaran masyarakat perlu terus ditingkatkan meski ada kebijakan", "Semua negara sudah melarang plastik", "Biota laut tidak terpengaruh sampah plastik", "Plastik sekali pakai tidak berbahaya"], "B",
                          "Kalimat terakhir paragraf menegaskan bahwa kesadaran masyarakat masih perlu terus ditingkatkan."),
                        Q("Hubungan antar kalimat pada paragraf tersebut bersifat...",
                          ["perbandingan", "sebab-akibat dan penegasan", "pertentangan tanpa hubungan", "kronologis peristiwa", "tidak berhubungan"], "B",
                          "Paragraf menjelaskan masalah (sebab), upaya yang dilakukan (akibat/respons), lalu penegasan bahwa kesadaran perlu ditingkatkan."),
                    ]),
                ],
            },
            {
                "code": "LBE", "name": "Literasi Bahasa Inggris",
                "description": "Latihan pemahaman bacaan Bahasa Inggris gaya UTBK.",
                "courses": [
                    C("Latihan Literasi Bahasa Inggris", "Soal pemahaman bacaan berbahasa Inggris bergaya UTBK.", [
                        Q("\"Renewable energy sources, such as solar and wind power, are becoming increasingly important as the world seeks to reduce its dependence on fossil fuels. Unlike coal or oil, these sources do not produce harmful emissions when generating electricity. However, the transition to renewable energy still faces challenges, including high initial costs and the need for reliable energy storage systems.\" What is the main topic of the passage?",
                          ["The history of fossil fuels", "The growing importance and challenges of renewable energy", "How solar panels are made", "The cost of oil production", "Energy storage systems only"], "B",
                          "Teks membahas pentingnya energi terbarukan yang semakin meningkat serta tantangan yang masih dihadapi."),
                        Q("According to the passage, what advantage do renewable sources have over fossil fuels?",
                          ["They are cheaper to install", "They do not produce harmful emissions", "They require no storage", "They are used more widely today", "They generate more electricity"], "B",
                          "Teks menyebutkan sumber energi terbarukan tidak menghasilkan emisi berbahaya saat menghasilkan listrik."),
                        Q("The word \"transition\" in the passage most nearly means...",
                          ["destruction", "change/shift", "investment", "reduction", "production"], "B",
                          "\"Transition\" berarti proses perubahan atau peralihan dari satu keadaan ke keadaan lain."),
                        Q("What challenge is mentioned regarding renewable energy?",
                          ["Lack of public interest", "High initial costs and storage issues", "Government bans", "Too much electricity generated", "Shortage of workers"], "B",
                          "Teks menyebutkan tantangan berupa biaya awal yang tinggi dan kebutuhan sistem penyimpanan energi."),
                        Q("What can be inferred from the passage?",
                          ["Fossil fuels will be banned immediately", "Renewable energy adoption is growing but not without obstacles", "Solar power produces harmful emissions", "Wind power is no longer used", "Energy storage is not important"], "B",
                          "Simpulan yang tepat adalah adopsi energi terbarukan terus berkembang meski masih menghadapi berbagai tantangan."),
                    ]),
                ],
            },
            {
                "code": "PM", "name": "Penalaran Matematika",
                "description": "Latihan penalaran kuantitatif dan matematika terapan gaya UTBK.",
                "courses": [
                    C("Latihan Penalaran Matematika", "Soal penalaran kuantitatif bergaya UTBK.", [
                        Q("Sebuah toko memberikan diskon 20% untuk barang seharga Rp150.000. Harga setelah diskon adalah...",
                          ["Rp100.000", "Rp110.000", "Rp120.000", "Rp130.000", "Rp140.000"], "C",
                          "Diskon = 20% x 150.000 = 30.000, sehingga harga setelah diskon = 150.000 - 30.000 = 120.000."),
                        Q("Jika kecepatan rata-rata sebuah mobil 60 km/jam, waktu yang dibutuhkan untuk menempuh jarak 150 km adalah...",
                          ["2 jam", "2,5 jam", "3 jam", "3,5 jam", "4 jam"], "B",
                          "Waktu = jarak / kecepatan = 150 / 60 = 2,5 jam."),
                        Q("Perbandingan uang Andi dan Budi adalah 3:5. Jika jumlah uang mereka Rp160.000, uang Budi adalah...",
                          ["Rp60.000", "Rp80.000", "Rp100.000", "Rp120.000", "Rp140.000"], "C",
                          "Total bagian = 3 + 5 = 8, uang Budi = 5/8 x 160.000 = 100.000."),
                        Q("Sebuah data nilai ujian: 70, 80, 90, 60, 100. Rata-rata nilai tersebut adalah...",
                          ["70", "75", "80", "85", "90"], "C",
                          "Jumlah nilai = 400, rata-rata = 400 / 5 = 80."),
                        Q("Jika 2 pekerja menyelesaikan suatu pekerjaan dalam 12 hari, maka 4 pekerja (dengan laju kerja sama) akan menyelesaikan pekerjaan yang sama dalam...",
                          ["3 hari", "6 hari", "8 hari", "12 hari", "24 hari"], "B",
                          "Total hari-kerja tetap = 2 x 12 = 24 hari-kerja, sehingga dengan 4 pekerja = 24 / 4 = 6 hari."),
                    ]),
                ],
            },
        ],
    },
]

DEMO_USER = {"email": "daffa@gmail.com", "password": "1234567890", "full_name": "Daffa"}
ADMIN_USER = {"email": "admin@gmail.com", "password": "adminajah", "full_name": "Admin Course"}


def P(prompt, steps, answer):
    return {"prompt": prompt, "steps": steps, "answer": answer}


def T(chapter_label, title, summary, formula, problems):
    return {
        "chapter_label": chapter_label,
        "title": title,
        "summary": summary,
        "formula": formula,
        "problems": problems,
    }


# Grounded in the official Kemdikbud "Buku Siswa" Kurikulum Merdeka textbooks
# found under Downloads/Math (daftar isi read directly from each grade's PDF).
MATH_CURRICULUM = [
    {
        "grade": {"code": "7", "name": "Kelas 7", "order": 1},
        "topics": [
            T("Bab 1 - Bilangan Bulat", "Operasi Hitung Bilangan Bulat",
              "Aturan menjumlahkan, mengurangkan, mengalikan, dan membagi bilangan bulat positif, negatif, dan nol.",
              "a + (-b) = a - b\na - (-b) = a + b\n(+)x(+)=(+), (-)x(-)=(+), (+)x(-)=(-)\n(+):(+)=(+), (-):(-)=(+), (+):(-)=(-)",
              [
                  P("Suhu di Puncak Jaya adalah -5°C. Jika suhu naik 12°C, berapa suhu sekarang?",
                    ["Suhu awal = -5°C", "Kenaikan suhu = +12°C", "Suhu akhir = -5 + 12", "-5 + 12 = 7"], "7°C"),
                  P("Hitunglah hasil dari -8 - (-15) + 3.",
                    ["-8 - (-15) = -8 + 15 = 7 (mengurangi bilangan negatif sama dengan menambah lawannya)", "7 + 3 = 10"], "10"),
                  P("Hasil dari (-6) x 4 : (-3) adalah...",
                    ["(-6) x 4 = -24 (positif dikali negatif menghasilkan negatif)", "-24 : (-3) = 8 (negatif dibagi negatif menghasilkan positif)"], "8"),
              ]),
            T("Bab 4 - Bentuk Aljabar", "Operasi Bentuk Aljabar",
              "Menyederhanakan bentuk aljabar dengan menjumlahkan suku sejenis, dan mengalikan bentuk aljabar dengan sifat distributif.",
              "Suku sejenis: ax + bx = (a+b)x\nSifat distributif: a(b+c) = ab + ac\n(a+b)(c+d) = ac + ad + bc + bd",
              [
                  P("Sederhanakan bentuk aljabar berikut: 5x + 3y - 2x + 7y",
                    ["Kelompokkan suku sejenis: (5x - 2x) + (3y + 7y)", "5x - 2x = 3x", "3y + 7y = 10y", "Hasil: 3x + 10y"], "3x + 10y"),
                  P("Jabarkan bentuk aljabar: 4(2x - 3)",
                    ["Gunakan sifat distributif: 4(2x-3) = 4(2x) - 4(3)", "4(2x) = 8x", "4(3) = 12", "Hasil: 8x - 12"], "8x - 12"),
                  P("Jabarkan dan sederhanakan: (x + 2)(x + 5)",
                    ["Gunakan sifat distributif: (x+2)(x+5) = x.x + x.5 + 2.x + 2.5", "= x² + 5x + 2x + 10", "Gabungkan suku sejenis: 5x + 2x = 7x", "Hasil: x² + 7x + 10"], "x² + 7x + 10"),
              ]),
            T("Bab 3 - Rasio", "Rasio dan Skala",
              "Rasio membandingkan dua besaran sejenis; skala adalah rasio antara ukuran gambar/peta dengan ukuran sebenarnya.",
              "Rasio a:b = a/b\nSkala = Ukuran pada peta : Ukuran sebenarnya\nUkuran sebenarnya = Ukuran pada peta ÷ Skala",
              [
                  P("Perbandingan kelereng Andi dan Budi adalah 3:5. Jika jumlah kelereng mereka 64, berapa kelereng Andi?",
                    ["Total bagian = 3 + 5 = 8 bagian", "Nilai 1 bagian = 64 ÷ 8 = 8", "Kelereng Andi = 3 x 8 = 24"], "24 kelereng"),
                  P("Sebuah peta berskala 1:2.000.000. Jika jarak dua kota pada peta 4 cm, berapa jarak sebenarnya?",
                    ["Jarak sebenarnya = jarak pada peta x penyebut skala", "= 4 cm x 2.000.000 = 8.000.000 cm", "Ubah ke km: 8.000.000 cm = 80 km"], "80 km"),
                  P("Untuk 6 gelas jus dibutuhkan 4 buah jeruk. Berapa jeruk dibutuhkan untuk 15 gelas jus?",
                    ["Rasio jeruk:gelas = 4:6 = 2:3", "Perbandingan senilai: 2/3 = x/15", "x = (2 x 15)/3 = 30/3", "x = 10"], "10 buah jeruk"),
              ]),
        ],
    },
    {
        "grade": {"code": "8", "name": "Kelas 8", "order": 2},
        "topics": [
            T("Bab 2 - Teorema Pythagoras", "Teorema Pythagoras",
              "Pada segitiga siku-siku, kuadrat sisi miring (hipotenusa) sama dengan jumlah kuadrat dua sisi lainnya.",
              "c² = a² + b² (c = sisi miring)\na = √(c² - b²)\nb = √(c² - a²)",
              [
                  P("Sebuah segitiga siku-siku memiliki sisi tegak 6 cm dan 8 cm. Berapa panjang sisi miringnya?",
                    ["c² = a² + b²", "c² = 6² + 8² = 36 + 64 = 100", "c = √100 = 10"], "10 cm"),
                  P("Tangga sepanjang 13 m disandarkan pada tembok. Jarak kaki tangga ke tembok 5 m. Berapa tinggi tangga menyentuh tembok?",
                    ["c = 13 m (sisi miring), a = 5 m", "b² = c² - a² = 13² - 5² = 169 - 25 = 144", "b = √144 = 12"], "12 m"),
                  P("Apakah segitiga dengan sisi 9 cm, 12 cm, dan 15 cm merupakan segitiga siku-siku?",
                    ["Sisi terpanjang 15 sebagai c, sisi lain a=9, b=12", "a² + b² = 9² + 12² = 81 + 144 = 225", "c² = 15² = 225", "Karena a²+b² = c² (225=225), segitiga tersebut siku-siku"], "Ya, siku-siku (tripel Pythagoras 9-12-15)"),
              ]),
            T("Bab 3 - Persamaan Linier Satu Variabel", "Persamaan Linear Satu Variabel",
              "Persamaan dengan satu variabel berpangkat satu, diselesaikan dengan menjaga kesetaraan kedua ruas.",
              "ax + b = c  →  x = (c - b) / a",
              [
                  P("Selesaikan persamaan: 3x + 7 = 22",
                    ["3x + 7 = 22", "Kurangi kedua ruas dengan 7: 3x = 15", "Bagi kedua ruas dengan 3: x = 5"], "x = 5"),
                  P("Selesaikan persamaan: 5x - 4 = 2x + 11",
                    ["5x - 4 = 2x + 11", "Kurangi 2x dari kedua ruas: 3x - 4 = 11", "Tambah 4 ke kedua ruas: 3x = 15", "Bagi 3: x = 5"], "x = 5"),
                  P("Keliling persegi panjang 34 cm. Panjangnya 3 cm lebih dari lebarnya. Tentukan lebarnya.",
                    ["Misal lebar = x, panjang = x + 3", "Keliling = 2(p+l) = 2(x+3+x) = 34", "2(2x+3) = 34 → 4x + 6 = 34", "4x = 28 → x = 7"], "Lebar = 7 cm"),
              ]),
            T("Bab 5 - Persamaan Garis Lurus", "Persamaan Garis Lurus",
              "Persamaan garis lurus berbentuk y = mx + c, dengan m = gradien dan c = titik potong sumbu y.",
              "y = mx + c\nGradien dua titik: m = (y2-y1)/(x2-x1)\nGaris melalui satu titik: y - y1 = m(x - x1)",
              [
                  P("Tentukan gradien garis yang melalui titik (2,3) dan (6,11).",
                    ["m = (y2-y1)/(x2-x1)", "m = (11-3)/(6-2) = 8/4", "m = 2"], "m = 2"),
                  P("Tentukan persamaan garis melalui titik (1,4) dengan gradien 3.",
                    ["y - y1 = m(x - x1)", "y - 4 = 3(x - 1)", "y - 4 = 3x - 3", "y = 3x + 1"], "y = 3x + 1"),
                  P("Diketahui garis y = 2x + 5. Tentukan titik potong dengan sumbu x dan sumbu y.",
                    ["Titik potong sumbu y: x=0 → y = 2(0)+5 = 5, titik (0,5)", "Titik potong sumbu x: y=0 → 0 = 2x+5", "2x = -5 → x = -2,5, titik (-2,5, 0)"], "(0,5) dan (-2,5, 0)"),
              ]),
        ],
    },
    {
        "grade": {"code": "9", "name": "Kelas 9", "order": 3},
        "topics": [
            T("Bab 1 - SPLDV", "Sistem Persamaan Linear Dua Variabel",
              "Sistem dua persamaan linear dua variabel, diselesaikan dengan metode substitusi, eliminasi, atau campuran.",
              "Eliminasi: samakan koefisien salah satu variabel, jumlahkan/kurangkan kedua persamaan\nSubstitusi: nyatakan satu variabel dalam variabel lain",
              [
                  P("Selesaikan dengan eliminasi: 2x + y = 10 dan x - y = 2",
                    ["2x + y = 10 ...(1)", "x - y = 2 ...(2)", "Jumlahkan (1)+(2): 3x = 12 → x = 4", "Substitusi ke (2): 4 - y = 2 → y = 2"], "x = 4, y = 2"),
                  P("Selesaikan dengan substitusi: y = x + 3 dan 2x + y = 15",
                    ["Substitusi y=x+3 ke persamaan kedua: 2x + (x+3) = 15", "3x + 3 = 15 → 3x = 12 → x = 4", "y = x + 3 = 4 + 3 = 7"], "x = 4, y = 7"),
                  P("Harga 2 buku + 3 pensil = Rp16.000. Harga 4 buku + 1 pensil = Rp22.000. Tentukan harga 1 buku.",
                    ["Misal buku=x, pensil=y: 2x+3y=16000 ...(1), 4x+y=22000 ...(2)", "Kalikan (2) dengan 3: 12x+3y=66000 ...(3)", "(3)-(1): 10x = 50000", "x = 5000"], "Harga 1 buku = Rp5.000"),
              ]),
            T("Bab 2 - Bangun Ruang Sisi Lengkung", "Volume Tabung, Kerucut, dan Bola",
              "Menghitung volume bangun ruang sisi lengkung menggunakan konstanta π.",
              "Volume Tabung = π r² t\nVolume Kerucut = (1/3) π r² t\nVolume Bola = (4/3) π r³",
              [
                  P("Tabung berjari-jari 7 cm dan tinggi 10 cm. Hitung volumenya (π=22/7).",
                    ["Volume = π r² t", "= 22/7 x 7² x 10 = 22/7 x 49 x 10", "= 22 x 7 x 10 = 1540"], "1.540 cm³"),
                  P("Kerucut berjari-jari alas 6 cm dan tinggi 14 cm. Hitung volumenya (π=22/7).",
                    ["Volume = (1/3) π r² t", "= (1/3) x 22/7 x 36 x 14", "= (1/3) x 22 x 36 x 2 = (1/3) x 1584"], "528 cm³"),
                  P("Bola berjari-jari 21 cm. Hitung volumenya (π=22/7).",
                    ["Volume = (4/3) π r³", "21³ = 9261", "22/7 x 9261 = 29106", "(4/3) x 29106 = 38808"], "38.808 cm³"),
              ]),
            T("Bab 4 - Peluang dan Pemilihan Sampel", "Peluang Kejadian",
              "Peluang suatu kejadian adalah perbandingan banyak kejadian yang diharapkan dengan banyak seluruh kejadian yang mungkin.",
              "P(A) = n(A) / n(S)\n0 ≤ P(A) ≤ 1\nFrekuensi Harapan = P(A) x banyak percobaan",
              [
                  P("Sebuah dadu dilempar sekali. Berapa peluang muncul mata dadu genap?",
                    ["S = {1,2,3,4,5,6}, n(S)=6", "A = mata dadu genap = {2,4,6}, n(A)=3", "P(A) = 3/6 = 1/2"], "1/2"),
                  P("Kotak berisi 4 bola merah dan 6 bola putih. Diambil satu bola acak. Peluang terambil bola merah?",
                    ["Total bola = 10, n(S)=10", "n(A) = bola merah = 4", "P(A) = 4/10 = 2/5"], "2/5"),
                  P("Sebuah koin dilempar 50 kali. Berapa frekuensi harapan muncul sisi angka?",
                    ["P(angka) = 1/2", "Frekuensi Harapan = P(A) x banyak percobaan", "= 1/2 x 50 = 25"], "25 kali"),
              ]),
        ],
    },
    {
        "grade": {"code": "10", "name": "Kelas 10", "order": 4},
        "topics": [
            T("Bab 1 - Eksponen", "Eksponen dan Bentuk Akar",
              "Aturan pangkat (eksponen) dan operasi bentuk akar.",
              "a^m x a^n = a^(m+n)\na^m / a^n = a^(m-n)\n(a^m)^n = a^(mn)\n√a x √b = √(ab)",
              [
                  P("Sederhanakan: 2³ x 2⁴",
                    ["Gunakan a^m x a^n = a^(m+n)", "2³ x 2⁴ = 2^(3+4) = 2⁷", "2⁷ = 128"], "128"),
                  P("Sederhanakan: (3²)³",
                    ["Gunakan (a^m)^n = a^(mn)", "(3²)³ = 3^(2x3) = 3⁶", "3⁶ = 729"], "729"),
                  P("Sederhanakan bentuk akar: √12 + √27",
                    ["√12 = √(4x3) = 2√3", "√27 = √(9x3) = 3√3", "2√3 + 3√3 = 5√3"], "5√3"),
              ]),
            T("Bab 3 - Perbandingan Trigonometri", "Perbandingan Trigonometri",
              "Perbandingan sisi-sisi pada segitiga siku-siku terhadap salah satu sudutnya.",
              "sin θ = depan/miring\ncos θ = samping/miring\ntan θ = depan/samping = sin θ/cos θ",
              [
                  P("Pada segitiga siku-siku, sisi depan sudut θ=6, sisi miring=10, sisi samping=8. Tentukan sin θ dan cos θ.",
                    ["sin θ = depan/miring = 6/10 = 3/5", "cos θ = samping/miring = 8/10 = 4/5"], "sin θ = 3/5, cos θ = 4/5"),
                  P("Tiang setinggi 12 m membentuk sudut elevasi 30° dari titik pengamatan. Berapa jarak titik pengamatan ke kaki tiang (tan 30° ≈ 0,577)?",
                    ["tan θ = tinggi/jarak", "tan 30° = 12/jarak", "jarak = 12/0,577 ≈ 20,8"], "≈ 20,8 m"),
                  P("Tentukan nilai dari sin 30° + cos 60°.",
                    ["sin 30° = 1/2 (sudut istimewa)", "cos 60° = 1/2 (sudut istimewa)", "1/2 + 1/2 = 1"], "1"),
              ]),
            T("Bab 2 - Barisan dan Deret", "Barisan dan Deret",
              "Barisan aritmetika memiliki beda tetap; barisan geometri memiliki rasio tetap.",
              "Barisan Aritmetika: Un = a + (n-1)b\nDeret Aritmetika: Sn = n/2 (2a + (n-1)b)\nBarisan Geometri: Un = a.r^(n-1)",
              [
                  P("Tentukan suku ke-10 dari barisan aritmetika 3, 7, 11, 15, ...",
                    ["a=3, b=7-3=4", "Un = a + (n-1)b", "U10 = 3 + (10-1)(4) = 3 + 36 = 39"], "39"),
                  P("Tentukan jumlah 20 suku pertama deret aritmetika 2 + 5 + 8 + 11 + ...",
                    ["a=2, b=3, n=20", "Sn = n/2 (2a + (n-1)b)", "S20 = 10(4 + 57) = 10 x 61 = 610"], "610"),
                  P("Tentukan suku ke-6 dari barisan geometri 2, 6, 18, 54, ...",
                    ["a=2, r=6/2=3", "Un = a.r^(n-1)", "U6 = 2.3^5 = 2 x 243 = 486"], "486"),
              ]),
        ],
    },
    {
        "grade": {"code": "11", "name": "Kelas 11", "order": 5},
        "topics": [
            T("Bab 1 - Komposisi Fungsi dan Fungsi Invers", "Komposisi Fungsi dan Fungsi Invers",
              "Komposisi fungsi menggabungkan dua fungsi menjadi satu; fungsi invers adalah kebalikan dari suatu fungsi.",
              "(f∘g)(x) = f(g(x))\nJika y = f(x), tukar x dan y lalu selesaikan untuk y untuk mendapat f⁻¹(x)",
              [
                  P("Diketahui f(x) = 2x + 3 dan g(x) = x². Tentukan (f∘g)(x).",
                    ["(f∘g)(x) = f(g(x)) = f(x²)", "= 2(x²) + 3"], "2x² + 3"),
                  P("Diketahui f(x) = 3x - 6. Tentukan f⁻¹(x).",
                    ["Misal y = 3x - 6", "Tukar x dan y: x = 3y - 6", "3y = x + 6 → y = (x+6)/3"], "f⁻¹(x) = (x + 6)/3"),
                  P("Diketahui f(x) = x + 4 dan g(x) = 2x - 1. Tentukan (g∘f)(3).",
                    ["f(3) = 3 + 4 = 7", "(g∘f)(3) = g(f(3)) = g(7)", "g(7) = 2(7) - 1 = 13"], "13"),
              ]),
            T("Bab 2 - Lingkaran", "Persamaan Lingkaran",
              "Persamaan lingkaran dengan pusat (a,b) dan jari-jari r.",
              "(x-a)² + (y-b)² = r²\nPusat (0,0): x² + y² = r²",
              [
                  P("Tentukan persamaan lingkaran dengan pusat (2,-3) dan jari-jari 5.",
                    ["(x-a)² + (y-b)² = r²", "(x-2)² + (y-(-3))² = 5²", "(x-2)² + (y+3)² = 25"], "(x-2)² + (y+3)² = 25"),
                  P("Tentukan pusat dan jari-jari lingkaran x² + y² = 49.",
                    ["Bandingkan dengan x²+y²=r²", "r² = 49 → r = 7", "Pusat = (0,0)"], "Pusat (0,0), jari-jari 7"),
                  P("Lingkaran berpusat di (1,2) melalui titik (4,6). Tentukan persamaannya.",
                    ["r = √((4-1)² + (6-2)²) = √(9+16) = √25 = 5", "Persamaan: (x-1)² + (y-2)² = 5²"], "(x-1)² + (y-2)² = 25"),
              ]),
            T("Bab 3 - Statistika", "Analisis Korelasi dan Regresi",
              "Koefisien korelasi (r) mengukur kekuatan hubungan antar dua variabel, bernilai antara -1 dan 1.",
              "-1 ≤ r ≤ 1\nr mendekati ±1: hubungan kuat, r mendekati 0: hubungan lemah\nKoefisien determinasi = r²",
              [
                  P("Koefisien korelasi jam belajar dan nilai ujian adalah r=0,85. Apa artinya?",
                    ["|r|=0,85 mendekati 1 → hubungan sangat kuat", "Tanda positif → hubungan searah"], "Hubungan positif yang kuat antara jam belajar dan nilai ujian"),
                  P("Koefisien korelasi dua variabel adalah r=-0,9. Apa yang dapat disimpulkan?",
                    ["|r|=0,9 mendekati 1 → hubungan sangat kuat", "Tanda negatif → hubungan berlawanan arah"], "Hubungan negatif yang kuat (berbanding terbalik)"),
                  P("Jika r=0,6, berapa koefisien determinasinya dalam persen?",
                    ["Koefisien determinasi = r²", "= 0,6² = 0,36", "0,36 x 100% = 36%"], "36%"),
              ]),
        ],
    },
    {
        "grade": {"code": "12", "name": "Kelas 12", "order": 6},
        "topics": [
            T("Bab 2 - Investasi dan Pinjaman", "Bunga Tunggal dan Bunga Majemuk",
              "Bunga tunggal dihitung dari modal awal tetap; bunga majemuk dihitung dari modal yang terus bertambah.",
              "Bunga Tunggal: Bn = M x i x n\nModal Akhir Tunggal: Mn = M(1 + i.n)\nModal Akhir Majemuk: Mn = M(1+i)^n",
              [
                  P("Tabungan Rp2.000.000 dengan bunga tunggal 5% per tahun. Berapa bunga setelah 3 tahun?",
                    ["Bn = M x i x n", "= 2.000.000 x 0,05 x 3", "= 300.000"], "Rp300.000"),
                  P("Modal Rp1.000.000 dengan bunga majemuk 10% per tahun. Berapa modal akhir setelah 2 tahun?",
                    ["Mn = M(1+i)^n", "= 1.000.000 (1,1)²", "= 1.000.000 x 1,21 = 1.210.000"], "Rp1.210.000"),
                  P("Modal Rp5.000.000 dengan bunga tunggal 8% per tahun. Modal akhir setelah 6 bulan?",
                    ["n = 0,5 tahun", "Mn = M(1 + i.n) = 5.000.000(1 + 0,08x0,5)", "= 5.000.000 x 1,04 = 5.200.000"], "Rp5.200.000"),
              ]),
            T("Bab 3 - Kaidah Pencacahan", "Permutasi dan Kombinasi",
              "Permutasi memperhatikan urutan, kombinasi tidak memperhatikan urutan.",
              "Permutasi: P(n,r) = n!/(n-r)!\nKombinasi: C(n,r) = n!/(r!(n-r)!)",
              [
                  P("Dari 5 orang, dipilih ketua dan sekretaris (urutan diperhatikan). Berapa cara?",
                    ["Permutasi karena urutan/jabatan diperhatikan", "P(5,2) = 5!/(5-2)! = 5!/3!", "= 5 x 4 = 20"], "20 cara"),
                  P("Dari 8 pemain, dipilih 3 orang mewakili tim (urutan tidak diperhatikan). Berapa cara?",
                    ["Kombinasi karena urutan tidak diperhatikan", "C(8,3) = 8!/(3!x5!) = (8x7x6)/(3x2x1)", "= 336/6 = 56"], "56 cara"),
                  P("Plat nomor terdiri 2 huruf (26 pilihan, boleh berulang) + 3 angka (10 pilihan, boleh berulang). Berapa kemungkinan plat nomor?",
                    ["Aturan pengisian tempat: kalikan semua pilihan", "26 x 26 x 10 x 10 x 10", "= 676 x 1000 = 676.000"], "676.000 plat nomor"),
              ]),
            T("Bab 4 - Peluang", "Peluang Kejadian Majemuk",
              "Peluang gabungan dua kejadian atau lebih, termasuk kejadian saling lepas dan saling bebas.",
              "Saling Lepas: P(A∪B) = P(A) + P(B)\nTidak Saling Lepas: P(A∪B) = P(A) + P(B) - P(A∩B)\nSaling Bebas: P(A∩B) = P(A) x P(B)",
              [
                  P("Dadu dilempar sekali. Peluang muncul mata dadu 2 atau 5 (saling lepas)?",
                    ["P(2)=1/6, P(5)=1/6", "Saling lepas: P(2 atau 5) = P(2)+P(5)", "= 1/6 + 1/6 = 1/3"], "1/3"),
                  P("Dua koin dilempar bersamaan. Peluang muncul gambar pada koin 1 DAN angka pada koin 2 (saling bebas)?",
                    ["P(gambar koin1) = 1/2, P(angka koin2) = 1/2", "Saling bebas: P(A∩B) = P(A) x P(B)", "= 1/2 x 1/2 = 1/4"], "1/4"),
                  P("Dari 52 kartu bridge, peluang terambil kartu As atau Hati (tidak saling lepas)?",
                    ["P(As)=4/52, P(Hati)=13/52, P(As∩Hati)=1/52 (As Hati)", "P(As atau Hati) = P(As)+P(Hati)-P(As∩Hati)", "= 4/52+13/52-1/52 = 16/52 = 4/13"], "4/13"),
              ]),
        ],
    },
]

# Reference book catalog -- files live under BACKEND/subjects/Math/ (moved there
# from the Kemdikbud "Buku Sekolah Elektronik" download). Paths are relative to
# BACKEND/subjects/. Only student-facing books (Buku Siswa) for grades 7-12 are
# cataloged; teacher guides (Buku Guru) and SD-level books were left out of the
# installable library for now.
BOOKS = [
    {"code": "math-7-primary", "grade_code": "7", "book_type": "siswa", "order": 1,
     "title": "Matematika untuk SMP/MTs Kelas VII", "author": "Dicky Susanto, dkk. (Kemdikbud, 2022)",
     "description": "Buku siswa utama Kurikulum Merdeka untuk Matematika kelas VII.",
     "file_path": "Math/Kelas 7/Matematika-BS-KLS-VII.pdf"},
    {"code": "math-7-sm1", "grade_code": "7", "book_type": "siswa", "order": 2,
     "title": "Matematika SMP Kelas 7 - Semester 1", "author": "Kemdikbud",
     "description": "Edisi cetak semester 1 untuk Matematika kelas VII.",
     "file_path": "Math/Kelas 7/Matematika Sm1 SMP Kelas 7 BS press.pdf"},
    {"code": "math-7-sm2", "grade_code": "7", "book_type": "siswa", "order": 3,
     "title": "Matematika SMP Kelas 7 - Semester 2", "author": "Kemdikbud",
     "description": "Edisi cetak semester 2 untuk Matematika kelas VII.",
     "file_path": "Math/Kelas 7/Matematika Sm2 SMP Kelas 7 BS press.pdf"},

    {"code": "math-8-primary", "grade_code": "8", "book_type": "siswa", "order": 1,
     "title": "Matematika untuk SMP/MTs Kelas VIII", "author": "Mohammad Tohir, dkk. (Kemdikbud, 2022)",
     "description": "Buku siswa utama Kurikulum Merdeka untuk Matematika kelas VIII.",
     "file_path": "Math/Kelas 8/Matematika-BS-KLS-VIII-Baru.pdf"},
    {"code": "math-8-sm1", "grade_code": "8", "book_type": "siswa", "order": 2,
     "title": "Matematika SMP Kelas 8 - Semester 1", "author": "Kemdikbud",
     "description": "Edisi cetak semester 1 untuk Matematika kelas VIII.",
     "file_path": "Math/Kelas 8/Kelas 8 Matematika BS Sem 1 press.pdf"},
    {"code": "math-8-sm2", "grade_code": "8", "book_type": "siswa", "order": 3,
     "title": "Matematika SMP Kelas 8 - Semester 2", "author": "Kemdikbud",
     "description": "Edisi cetak semester 2 untuk Matematika kelas VIII.",
     "file_path": "Math/Kelas 8/Kelas 8 Matematika BS Sem 2 press.pdf"},

    {"code": "math-9-primary", "grade_code": "9", "book_type": "siswa", "order": 1,
     "title": "Matematika untuk SMP/MTs Kelas IX", "author": "Yosep Dwi Kristanto, dkk. (Kemdikbud, 2022)",
     "description": "Buku siswa utama Kurikulum Merdeka untuk Matematika kelas IX.",
     "file_path": "Math/Kelas 9/Matematika_BS_KLS_IX.pdf"},
    {"code": "math-9-press", "grade_code": "9", "book_type": "siswa", "order": 2,
     "title": "Matematika Kelas 9 - Edisi Cetak", "author": "Kemdikbud",
     "description": "Edisi cetak alternatif untuk Matematika kelas IX.",
     "file_path": "Math/Kelas 9/Kelas 9 MATEMATIKA BS press.pdf"},

    {"code": "math-10-primary", "grade_code": "10", "book_type": "siswa", "order": 1,
     "title": "Matematika untuk SMA/MA/SMK Kelas X (Edisi Revisi)", "author": "Kemdikbud",
     "description": "Buku siswa utama Kurikulum Merdeka untuk Matematika kelas X.",
     "file_path": "Math/Kelas 10/Matematika_BS_KLS_X_Rev.pdf"},
    {"code": "math-10-press", "grade_code": "10", "book_type": "siswa", "order": 2,
     "title": "Matematika Kelas X - Edisi Cetak", "author": "Kemdikbud",
     "description": "Edisi cetak alternatif untuk Matematika kelas X.",
     "file_path": "Math/Kelas 10/Kelas X Matematika BS press.pdf"},

    {"code": "math-11-primary", "grade_code": "11", "book_type": "siswa", "order": 1,
     "title": "Matematika untuk SMA/SMK Kelas XI", "author": "Dicky Susanto, dkk. (Kemdikbud, 2021)",
     "description": "Buku siswa utama Kurikulum Merdeka untuk Matematika Umum kelas XI.",
     "file_path": "Math/Kelas 11/Matematika-BS-KLS-XI.pdf"},
    {"code": "math-11-press", "grade_code": "11", "book_type": "siswa", "order": 2,
     "title": "Matematika Kelas XI - Edisi Cetak", "author": "Kemdikbud",
     "description": "Edisi cetak alternatif untuk Matematika kelas XI.",
     "file_path": "Math/Kelas 11/Matematika Kelas XI BS press.pdf"},
    {"code": "math-11-lanjut", "grade_code": "11", "book_type": "referensi", "order": 3,
     "title": "Matematika Tingkat Lanjut Kelas XI", "author": "Kemdikbud",
     "description": "Buku pengayaan untuk siswa peminatan yang mengambil Matematika Tingkat Lanjut.",
     "file_path": "Math/Kelas 11/Matematika_BS_KLS_XI_TL_Rev.pdf"},

    {"code": "math-12-primary", "grade_code": "12", "book_type": "siswa", "order": 1,
     "title": "Matematika untuk SMA/MA/SMK Kelas XII (Edisi Revisi)", "author": "Kemdikbud",
     "description": "Buku siswa utama Kurikulum Merdeka untuk Matematika Umum kelas XII.",
     "file_path": "Math/Kelas 12/Matematika_BS_KLS_XII_Rev.pdf"},
    {"code": "math-12-press", "grade_code": "12", "book_type": "siswa", "order": 2,
     "title": "Matematika Kelas XII - Edisi Cetak", "author": "Kemdikbud",
     "description": "Edisi cetak alternatif untuk Matematika kelas XII.",
     "file_path": "Math/Kelas 12/Kelas XII Matematika BS press.pdf"},
    {"code": "math-12-lanjut", "grade_code": "12", "book_type": "referensi", "order": 3,
     "title": "Matematika Lanjut Kelas XII", "author": "Kemdikbud",
     "description": "Buku pengayaan untuk siswa peminatan yang mengambil Matematika Lanjut.",
     "file_path": "Math/Kelas 12/Matematika-Lanjut-BS-KLS-XII.pdf"},
    {"code": "math-12-tl-rev", "grade_code": "12", "book_type": "referensi", "order": 4,
     "title": "Matematika Tingkat Lanjut Kelas XII (Revisi)", "author": "Kemdikbud",
     "description": "Edisi revisi buku pengayaan Matematika Tingkat Lanjut kelas XII.",
     "file_path": "Math/Kelas 12/Matematika_BS_XII_TL_Rev.pdf"},

    {"code": "math-sma-bigbook", "grade_code": None, "book_type": "referensi", "order": 99,
     "title": "Big Book Matematika SMA", "author": "Kemdikbud",
     "description": "Kumpulan rangkuman materi Matematika SMA lintas kelas -- referensi umum, tidak terikat satu kelas.",
     "file_path": "Math/Big-Book-matematika-SMA.pdf"},
]

# Maps a MathTopic title to the real book excerpt grounding it -- transcribed
# directly from the source PDF (not written by hand), with the printed page
# number for citation.
TOPIC_SOURCES = {
    "Operasi Hitung Bilangan Bulat": {
        "book_code": "math-7-primary", "page": "hal. 5",
        "excerpt": "Garis bilangan adalah garis yang berisi titik-titik di mana titik tersebut mewakili "
                   "bilangan tertentu. Garis bilangan juga dapat membantu dalam membandingkan dan melakukan "
                   "operasi hitung khususnya penjumlahan dan pengurangan bilangan bulat positif. Sisi sebelah "
                   "kiri dan kanan garis bilangan dibuat seperti tanda panah, hal ini berarti garis bilangan "
                   "panjangnya tidak terhingga.",
    },
    "Operasi Bentuk Aljabar": {
        "book_code": "math-7-primary", "page": "hal. 141",
        "excerpt": "Suku sejenis adalah suku yang memiliki variabel yang sama atau suku konstanta dalam "
                   "bentuk aljabar. Penjumlahan dan pengurangan suku-suku sejenis ini dapat kalian lakukan "
                   "dengan menggunakan sifat distributif dengan mengubah bentuk jabaran ke bentuk faktor, "
                   "seperti contoh berikut: 5x + 7x = (5 + 7)x = 12x, dan 15n − 2n = (15 − 2)n = 13n.",
    },
    "Rasio dan Skala": {
        "book_code": "math-7-primary", "page": "hal. 89",
        "excerpt": "Perbandingan banyak gelas berisi susu dengan banyak gelas berisi cokelat dapat ditulis "
                   "4 : 6 yang disederhanakan menjadi 2 : 3. Perhatikan bahwa tanda (:) bukan berarti "
                   "pembagian. Perbandingan banyak gelas berisi susu terhadap banyak gelas berisi cokelat "
                   "inilah yang disebut sebagai rasio.",
    },
    "Teorema Pythagoras": {
        "book_code": "math-8-primary", "page": "hal. 46",
        "excerpt": "Jembatan Kanor-Rengel melintasi Bengawan Solo dan menghubungkan Kecamatan Kanor dengan "
                   "Kecamatan Rengel. Bahan utama jembatan ini terbuat dari baja dan struktur utamanya adalah "
                   "segitiga siku-siku. Ilustrasi ini menunjukkan penerapan teorema Pythagoras dalam "
                   "kehidupan sehari-hari, paling sering digunakan dalam konstruksi bangunan, baik jembatan "
                   "maupun rumah.",
    },
    "Persamaan Linear Satu Variabel": {
        "book_code": "math-8-primary", "page": "hal. 101",
        "excerpt": "Variabel adalah huruf atau simbol yang digunakan untuk menyatakan suatu besaran atau "
                   "nilai yang tidak diketahui dan nilainya dapat berubah. Koefisien adalah bilangan yang "
                   "mewakili pengali variabel. Konstanta adalah bilangan yang memiliki nilai tetap.",
    },
    "Persamaan Garis Lurus": {
        "book_code": "math-8-primary", "page": "hal. 211",
        "excerpt": "Suatu perusahaan diizinkan untuk mengurangi nilai aset mereka. Depresiasi garis lurus "
                   "adalah istilah akuntansi untuk praktik ini. CV. Spirit 45 menghabiskan Rp360.000.000,00 "
                   "untuk sebuah truk baru. Nilai truk akan turun Rp12.000.000,00 setiap tahun. Harga "
                   "kendaraan dinyatakan dalam persamaan penyusutan y = 360.000.000 − 12.000.000x, dengan x "
                   "adalah umur truk dalam tahun.",
    },
    "Sistem Persamaan Linear Dua Variabel": {
        "book_code": "math-9-primary", "page": "hal. 2",
        "excerpt": "Dalam kehidupan sehari-hari, kita selalu menggunakan energi listrik misalnya untuk "
                   "sumber penerangan dan penghasil gerak. Panel surya merupakan salah satu sumber energi "
                   "listrik. Sistem persamaan linear dua variabel dapat digunakan untuk memodelkan dan "
                   "memecahkan permasalahan kontekstual yang berkaitan dengan perdagangan, investasi, dan "
                   "kecepatan.",
    },
    "Volume Tabung, Kerucut, dan Bola": {
        "book_code": "math-9-primary", "page": "hal. 112",
        "excerpt": "Sifat 2.13 Volume Tabung: Jika diketahui sebuah tabung memiliki jari-jari alas r dan "
                   "tinggi t, maka volume tabung tersebut dapat dicari dengan rumus Volume Tabung = Luas "
                   "Alas × Tinggi = πr²t.",
    },
    "Peluang Kejadian": {
        "book_code": "math-9-primary", "page": "hal. 223",
        "excerpt": "Banyak anggota ruang sampel disimbolkan dengan n(S). Sebagai contoh, ruang sampel dari "
                   "percobaan pelemparan dua koin memiliki 4 anggota, sehingga ruang sampel di contoh "
                   "tersebut memiliki banyak anggota n(S) = 4.",
    },
    "Eksponen dan Bentuk Akar": {
        "book_code": "math-10-primary", "page": "hal. 4",
        "excerpt": "Perkalian berulang adalah perkalian yang dilakukan secara berulang dengan faktor yang "
                   "sama. Misalnya, 2×2×2×2×2×2 ditulis dengan 2⁶, dan 5×5×5×5×5×5×5×5 ditulis dengan 5⁸. "
                   "Eksponen merupakan konsep matematika yang ada di sekitar kita dan sangat bermanfaat bagi "
                   "pemecahan masalah manusia.",
    },
    "Perbandingan Trigonometri": {
        "book_code": "math-10-primary", "page": "hal. 75",
        "excerpt": "Panjang garis keliling bumi adalah 40.030 km. Tahukah kamu kalau 2.000 tahun yang lalu "
                   "seorang matematikawan telah menemukan perkiraan bilangan yang sama? Bayangan dan "
                   "perbandingan sudut bayangan telah terbukti bermanfaat dalam kisah Eratosthenes mengukur "
                   "keliling bumi menggunakan konsep perbandingan trigonometri.",
    },
    "Barisan dan Deret": {
        "book_code": "math-10-primary", "page": "hal. 37",
        "excerpt": "Barisan dan deret sangat erat kaitannya dengan konsep pola bilangan yang telah kamu "
                   "pelajari pada jenjang SMP. Penerapan barisan dan deret sangat mudah ditemui dalam "
                   "kehidupan sehari-hari, seperti menghitung susunan kursi, mempelajari pembelahan bakteri, "
                   "menentukan panjang lintasan bola yang dipantulkan, hingga menghitung bunga uang.",
    },
    "Komposisi Fungsi dan Fungsi Invers": {
        "book_code": "math-11-primary", "page": "hal. 4",
        "excerpt": "Fungsi merupakan suatu relasi yang menghubungkan satu anggota dari suatu himpunan tepat "
                   "ke satu anggota di himpunan yang lain. Fungsi adalah relasi yang lebih spesifik. Fungsi "
                   "biasa dinyatakan dalam bentuk f(x) = y, di mana f merupakan fungsi, x merupakan variabel "
                   "masukan (input), dan y adalah variabel keluaran (output).",
    },
    "Persamaan Lingkaran": {
        "book_code": "math-11-primary", "page": "hal. 50",
        "excerpt": "Sudut pusat adalah sudut yang titik sudutnya terletak pada pusat lingkaran dan kaki-kaki "
                   "sudutnya adalah jari-jari lingkaran. Sudut keliling adalah sudut yang titik sudutnya "
                   "terletak pada lingkaran dan kaki-kakinya berupa tali busur -- yaitu ruas garis yang "
                   "menghubungkan dua titik pada lingkaran.",
    },
    "Analisis Korelasi dan Regresi": {
        "book_code": "math-11-primary", "page": "hal. 110",
        "excerpt": "Suatu korelasi memiliki suatu standar nilai tingkat korelasi. Nilai ini merupakan ukuran "
                   "deskriptif numerik dari korelasi yang disebut koefisien korelasi. Koefisien ini akan "
                   "memberikan informasi arah tren data dan sekaligus tingkat korelasinya apakah kuat, "
                   "sedang, atau lemah.",
    },
    "Bunga Tunggal dan Bunga Majemuk": {
        "book_code": "math-12-primary", "page": "hal. 37",
        "excerpt": "Koperasi simpan pinjam biasanya menggunakan bunga tunggal sebagai metode dalam transaksi "
                   "pembiayaan. Bunga tunggal merupakan imbalan yang diberikan oleh koperasi kepada nasabah "
                   "dalam periode tertentu secara tunggal. Suku bunga dapat diartikan sebagai balas jasa "
                   "yang diberikan nasabah kepada bank atas peminjaman uang dari bank, atau balas jasa yang "
                   "diberikan pihak bank kepada nasabah atas penyimpanan uang di bank.",
    },
    "Permutasi dan Kombinasi": {
        "book_code": "math-12-primary", "page": "hal. 126",
        "excerpt": "Menjelang pergantian kepengurusan OSIS SMA Semangat 45, akan dibentuk panitia inti "
                   "sebanyak 4 orang dari 9 calon. Karena susunan tidak diperhatikan dari orang yang dipilih, "
                   "digunakan formula kombinasi: C(n,r) = n!/(r!(n−r)!), sehingga C(9,4) = 9!/(4!·5!) = 126 "
                   "cara.",
    },
    "Peluang Kejadian Majemuk": {
        "book_code": "math-12-primary", "page": "hal. 127",
        "excerpt": "Blaise Pascal menulis beberapa karya tentang matematika, termasuk teori peluang. Masalah "
                   "perjudian memotivasi pengembangan teori peluang. Pada tahun 1654, ia meneliti masalah "
                   "peluang bersama Pierre de Fermat, matematikawan terkenal lainnya, dan menemukan bahwa "
                   "sistem permainan tidak akan pernah berpihak pada penjudi.",
    },
}

CMS_CONTENT = [
    {"title": "Pengenalan Bilangan Bulat", "description": "Video animasi pengantar operasi bilangan bulat untuk kelas 7.",
     "content_type": "video", "video_path": "kelas7-bilangan-bulat.mp4", "thumbnail_url": ""},
    {"title": "Membedah Teorema Pythagoras", "description": "Video pembuktian visual Teorema Pythagoras dan contoh penerapannya.",
     "content_type": "video", "video_path": "kelas8-pythagoras.mp4", "thumbnail_url": ""},
    {"title": "Trik Cepat Trigonometri Dasar", "description": "Video tips menghafal nilai trigonometri sudut istimewa.",
     "content_type": "video", "video_path": "kelas10-trigonometri.mp4", "thumbnail_url": ""},
    {"title": "Strategi Penalaran Umum UTBK", "description": "Video strategi mengerjakan soal penalaran umum UTBK dengan cepat dan tepat.",
     "content_type": "video", "video_path": "utbk-penalaran-umum.mp4", "thumbnail_url": ""},
    {"title": "Permutasi dan Kombinasi Tanpa Bingung", "description": "Video penjelasan perbedaan permutasi dan kombinasi dengan contoh soal kelas 12.",
     "content_type": "video", "video_path": "kelas12-permutasi-kombinasi.mp4", "thumbnail_url": ""},
]

# (course_title, subject_code) is used to look up a seeded course to attach the review to.
REVIEWS = [
    {"course_title": "Operasi Hitung Bilangan Cacah", "author_name": "Rani Puspita", "rating": 5,
     "comment": "Penjelasannya gampang dipahami, soal-soalnya juga mirip sama yang keluar di UAS kemarin."},
    {"course_title": "Operasi Hitung Bilangan Cacah", "author_name": "Fajar Nugroho", "rating": 4,
     "comment": "Bagus buat latihan anak SD, pembahasannya jelas."},
    {"course_title": "Bangun Datar dan Bangun Ruang", "author_name": "Siti Aminah", "rating": 5,
     "comment": "Akhirnya paham konsep Pythagoras dan bangun ruang, langkah-langkah pengerjaannya runtut banget."},
    {"course_title": "Fungsi & Persamaan Kuadrat", "author_name": "Bayu Saputra", "rating": 4,
     "comment": "Materinya lengkap, tapi semoga ke depannya ditambah lebih banyak soal HOTS."},
    {"course_title": "Latihan Penalaran Umum", "author_name": "Dewi Lestari", "rating": 5,
     "comment": "Sangat membantu persiapan UTBK, pembahasan logikanya detail dan mudah diikuti."},
    {"course_title": "Latihan Penalaran Matematika", "author_name": "Arif Rahman", "rating": 4,
     "comment": "Soal-soalnya menantang, cocok buat latihan sebelum tes beneran."},
]


def get_or_create_level(db, data):
    level = db.query(EducationLevel).filter(EducationLevel.code == data["code"]).first()
    if level:
        return level
    level = EducationLevel(**data)
    db.add(level)
    db.flush()
    return level


def get_or_create_subject(db, level_id, order, data):
    subject = (
        db.query(Subject)
        .filter(Subject.level_id == level_id, Subject.code == data["code"])
        .first()
    )
    if subject:
        return subject
    subject = Subject(level_id=level_id, code=data["code"], name=data["name"],
                       description=data["description"], order=order)
    db.add(subject)
    db.flush()
    return subject


def get_or_create_course(db, subject_id, order, title, description):
    course = db.query(Course).filter(Course.subject_id == subject_id, Course.title == title).first()
    if course:
        return course
    course = Course(subject_id=subject_id, title=title, description=description, order=order)
    db.add(course)
    db.flush()
    return course


def replace_questions(db, course_id, questions):
    # Upsert by (course_id, order) instead of delete-then-reinsert: seeded demo
    # QuizAttempts hold real FKs to these rows (quiz_answers.question_id), so
    # deleting them here would break re-running seed.py once any attempt --
    # demo or real -- references a course's questions.
    existing_by_order = {
        q.order: q
        for q in db.query(Question).filter(Question.course_id == course_id).all()
    }

    for order, item in enumerate(questions):
        options = item["options"]
        question = existing_by_order.pop(order, None)
        if not question:
            question = Question(course_id=course_id, order=order)
            db.add(question)

        question.prompt = item["prompt"]
        question.option_a = options[0]
        question.option_b = options[1]
        question.option_c = options[2]
        question.option_d = options[3]
        question.option_e = options[4] if len(options) > 4 else None
        question.correct_option = item["correct"]
        question.explanation = item["explanation"]

    # Any leftover rows are from a previously-longer question set for this
    # course; only safe to drop if no attempt has answered them.
    for stale in existing_by_order.values():
        if db.query(QuizAnswer).filter(QuizAnswer.question_id == stale.id).first():
            continue
        db.delete(stale)


def seed_curriculum(db):
    level_count = subject_count = course_count = question_count = 0

    for level_order, level_block in enumerate(CURRICULUM, start=1):
        level = get_or_create_level(db, level_block["level"])
        level_count += 1

        for subject_order, subject_block in enumerate(level_block["subjects"], start=1):
            subject = get_or_create_subject(db, level.id, subject_order, subject_block)
            subject_count += 1

            for course_order, course_block in enumerate(subject_block["courses"], start=1):
                course = get_or_create_course(
                    db, subject.id, course_order, course_block["title"], course_block["description"]
                )
                course_count += 1

                replace_questions(db, course.id, course_block["questions"])
                question_count += len(course_block["questions"])

    db.commit()
    return level_count, subject_count, course_count, question_count


def seed_user(db, user_data, is_admin=False):
    existing = db.query(User).filter(User.email == user_data["email"]).first()
    if existing:
        return existing

    user = User(
        email=user_data["email"],
        hashed_password=hash_password(user_data["password"]),
        full_name=user_data["full_name"],
        is_admin=is_admin,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_or_create_math_grade(db, data):
    grade = db.query(MathGrade).filter(MathGrade.code == data["code"]).first()
    if grade:
        return grade
    grade = MathGrade(**data)
    db.add(grade)
    db.flush()
    return grade


def get_or_create_math_topic(db, grade_id, order, block, book_id_by_code):
    topic = (
        db.query(MathTopic)
        .filter(MathTopic.grade_id == grade_id, MathTopic.title == block["title"])
        .first()
    )
    if not topic:
        topic = MathTopic(grade_id=grade_id, title=block["title"])
        db.add(topic)

    topic.chapter_label = block["chapter_label"]
    topic.summary = block["summary"]
    topic.formula = block["formula"]
    topic.order = order

    source = TOPIC_SOURCES.get(block["title"])
    if source:
        topic.book_id = book_id_by_code.get(source["book_code"])
        topic.source_excerpt = source["excerpt"]
        topic.source_page = source["page"]

    db.flush()
    return topic


def replace_math_problems(db, topic_id, problems):
    db.query(MathProblem).filter(MathProblem.topic_id == topic_id).delete()
    for order, item in enumerate(problems):
        db.add(MathProblem(
            topic_id=topic_id,
            prompt=item["prompt"],
            solution_steps="\n".join(item["steps"]),
            final_answer=item["answer"],
            order=order,
        ))


def seed_math_grades(db):
    for grade_block in MATH_CURRICULUM:
        get_or_create_math_grade(db, grade_block["grade"])
    db.commit()


def get_or_create_book(db, grade_id_by_code, data):
    book = db.query(Book).filter(Book.code == data["code"]).first()
    grade_id = grade_id_by_code.get(data["grade_code"]) if data["grade_code"] else None
    if not book:
        book = Book(code=data["code"])
        db.add(book)

    book.subject_code = "MATH"
    book.grade_id = grade_id
    book.title = data["title"]
    book.author = data["author"]
    book.description = data["description"]
    book.book_type = data["book_type"]
    book.file_path = data["file_path"]
    book.order = data["order"]
    db.flush()
    return book


def seed_books(db):
    grades = {g.code: g.id for g in db.query(MathGrade).all()}
    book_id_by_code = {}
    for data in BOOKS:
        book = get_or_create_book(db, grades, data)
        book_id_by_code[data["code"]] = book.id
    db.commit()
    return book_id_by_code


def seed_math_curriculum(db, book_id_by_code):
    grade_count = topic_count = problem_count = 0

    for grade_block in MATH_CURRICULUM:
        grade = get_or_create_math_grade(db, grade_block["grade"])
        grade_count += 1

        for order, topic_block in enumerate(grade_block["topics"], start=1):
            topic = get_or_create_math_topic(db, grade.id, order, topic_block, book_id_by_code)
            topic_count += 1

            replace_math_problems(db, topic.id, topic_block["problems"])
            problem_count += len(topic_block["problems"])

    db.commit()
    return grade_count, topic_count, problem_count


def seed_book_installs(db, demo_user):
    if db.query(BookInstall).count() > 0:
        return 0

    codes_to_install = ["math-7-primary", "math-8-primary", "math-10-primary"]
    installed = 0
    for code in codes_to_install:
        book = db.query(Book).filter(Book.code == code).first()
        if book:
            db.add(BookInstall(user_id=demo_user.id, book_id=book.id))
            installed += 1
    db.commit()
    return installed


DEMO_ATTEMPTS = [
    # (course_title, days_ago, correct_count out of 5) -- spread across levels/
    # subjects with a generally improving trend, for a realistic-looking
    # progress dashboard.
    ("Operasi Hitung Bilangan Cacah", 13, 2),
    ("Simple Present & Past Tense", 12, 3),
    ("Aljabar dan Persamaan Linear Satu Variabel", 10, 3),
    ("Sistem Organ pada Manusia", 9, 4),
    ("Fungsi & Persamaan Kuadrat", 7, 3),
    ("Trigonometri Dasar", 6, 4),
    ("Latihan Penalaran Umum", 4, 3),
    ("Latihan Literasi Bahasa Indonesia", 3, 4),
    ("Latihan Penalaran Matematika", 1, 4),
    ("Reading Comprehension: Descriptive Text", 0, 5),
]


def seed_demo_attempts(db, demo_user):
    if db.query(QuizAttempt).filter(QuizAttempt.user_id == demo_user.id).count() > 0:
        return 0

    seeded = 0
    for course_title, days_ago, correct_count in DEMO_ATTEMPTS:
        course = db.query(Course).filter(Course.title == course_title).first()
        if not course:
            continue

        questions = db.query(Question).filter(Question.course_id == course.id).order_by(Question.order).all()
        if not questions:
            continue

        total = len(questions)
        correct_count = min(correct_count, total)
        submitted_at = datetime.now(timezone.utc) - timedelta(days=days_ago, hours=random.randint(0, 12))

        answers = []
        for i, question in enumerate(questions):
            if i < correct_count:
                answers.append(QuizAnswer(question_id=question.id, selected_option=question.correct_option, is_correct=True))
            else:
                answers.append(QuizAnswer(question_id=question.id, selected_option=None, is_correct=False))

        attempt = QuizAttempt(
            user_id=demo_user.id,
            course_id=course.id,
            score=round((correct_count / total) * 100, 2),
            correct_count=correct_count,
            total_questions=total,
            submitted_at=submitted_at,
            answers=answers,
        )
        db.add(attempt)
        seeded += 1

    db.commit()
    return seeded


def seed_cms_content(db, admin_user):
    if db.query(ContentItem).count() > 0:
        return 0

    for item in CMS_CONTENT:
        db.add(ContentItem(**item, created_by_id=admin_user.id))
    db.commit()
    return len(CMS_CONTENT)


def seed_reviews(db):
    if db.query(Review).count() > 0:
        return 0

    seeded = 0
    for review in REVIEWS:
        course = db.query(Course).filter(Course.title == review["course_title"]).first()
        if not course:
            continue
        db.add(Review(
            course_id=course.id,
            user_id=None,
            author_name=review["author_name"],
            rating=review["rating"],
            comment=review["comment"],
        ))
        seeded += 1
    db.commit()
    return seeded


def main():
    print("Ensuring database exists...")
    ensure_database_exists()

    print("Creating tables (if not already present)...")
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        print("Seeding curriculum data...")
        levels, subjects, courses, questions = seed_curriculum(db)
        print(f"  -> {levels} levels, {subjects} subjects, {courses} courses, {questions} questions")

        print("Seeding demo user...")
        user = seed_user(db, DEMO_USER, is_admin=False)
        print(f"  -> demo user ready: {user.email} / {DEMO_USER['password']}")

        print("Seeding admin user...")
        admin = seed_user(db, ADMIN_USER, is_admin=True)
        print(f"  -> admin user ready: {admin.email} / {ADMIN_USER['password']}")

        print("Seeding math grades...")
        seed_math_grades(db)

        print("Seeding reference book catalog...")
        book_id_by_code = seed_books(db)
        print(f"  -> {len(book_id_by_code)} books cataloged from BACKEND/subjects/Math")

        print("Seeding math learning content...")
        grades, topics, problems = seed_math_curriculum(db, book_id_by_code)
        print(f"  -> {grades} grades, {topics} topics, {problems} worked problems")

        print("Seeding demo book installs...")
        install_count = seed_book_installs(db, user)
        print(f"  -> {install_count} books installed for demo user")

        print("Seeding demo quiz attempt history...")
        attempt_count = seed_demo_attempts(db, user)
        print(f"  -> {attempt_count} quiz attempts seeded for demo user's progress dashboard")

        print("Seeding CMS video content...")
        content_count = seed_cms_content(db, admin)
        print(f"  -> {content_count} CMS content items (video files not yet uploaded)")

        print("Seeding dummy reviews...")
        review_count = seed_reviews(db)
        print(f"  -> {review_count} reviews")
    finally:
        db.close()

    print("Seed complete.")


if __name__ == "__main__":
    main()
