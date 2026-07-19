"""
Idempotent seed script for the Course app.

Run with:  python seed.py   (from the BACKEND/ directory)

- Creates the `course` database and all tables if they don't exist yet
  (same dynamic provisioning logic the API server runs on startup).
- Seeds education levels, subjects, courses, and sample multiple-choice
  questions covering SD/SMP/SMA-MA-SMK/UTBK Indonesian test prep.
- Seeds a demo user: daffa@gmail.com / 1234567890
- Safe to re-run: levels/subjects/courses are looked up by unique code
  before inserting, and each course's questions are replaced fresh so
  the seeded content always matches what's defined below.
"""

from app.database import Base, SessionLocal, engine, ensure_database_exists
from app import models  # noqa: F401 -- registers all models on Base.metadata
from app.models.course import Course
from app.models.education_level import EducationLevel
from app.models.question import Question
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
    db.query(Question).filter(Question.course_id == course_id).delete()
    for order, item in enumerate(questions):
        options = item["options"]
        db.add(Question(
            course_id=course_id,
            prompt=item["prompt"],
            option_a=options[0],
            option_b=options[1],
            option_c=options[2],
            option_d=options[3],
            option_e=options[4] if len(options) > 4 else None,
            correct_option=item["correct"],
            explanation=item["explanation"],
            order=order,
        ))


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


def seed_demo_user(db):
    existing = db.query(User).filter(User.email == DEMO_USER["email"]).first()
    if existing:
        return existing

    user = User(
        email=DEMO_USER["email"],
        hashed_password=hash_password(DEMO_USER["password"]),
        full_name=DEMO_USER["full_name"],
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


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
        user = seed_demo_user(db)
        print(f"  -> demo user ready: {user.email} / {DEMO_USER['password']}")
    finally:
        db.close()

    print("Seed complete.")


if __name__ == "__main__":
    main()
