-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Jul 28, 2026 at 01:19 PM
-- Server version: 8.0.30
-- PHP Version: 8.1.10

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `course`
--

-- --------------------------------------------------------

--
-- Table structure for table `books`
--

CREATE TABLE `books` (
  `id` int NOT NULL,
  `code` varchar(64) COLLATE utf8mb4_unicode_ci NOT NULL,
  `subject_code` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `grade_id` int DEFAULT NULL,
  `title` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `author` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `book_type` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `file_path` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `order` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `books`
--

INSERT INTO `books` (`id`, `code`, `subject_code`, `grade_id`, `title`, `author`, `description`, `book_type`, `file_path`, `order`) VALUES
(1, 'math-7-primary', 'MATH', 1, 'Matematika untuk SMP/MTs Kelas VII', 'Dicky Susanto, dkk. (Kemdikbud, 2022)', 'Buku siswa utama Kurikulum Merdeka untuk Matematika kelas VII.', 'siswa', 'Math/Kelas 7/Matematika-BS-KLS-VII.pdf', 1),
(2, 'math-7-sm1', 'MATH', 1, 'Matematika SMP Kelas 7 - Semester 1', 'Kemdikbud', 'Edisi cetak semester 1 untuk Matematika kelas VII.', 'siswa', 'Math/Kelas 7/Matematika Sm1 SMP Kelas 7 BS press.pdf', 2),
(3, 'math-7-sm2', 'MATH', 1, 'Matematika SMP Kelas 7 - Semester 2', 'Kemdikbud', 'Edisi cetak semester 2 untuk Matematika kelas VII.', 'siswa', 'Math/Kelas 7/Matematika Sm2 SMP Kelas 7 BS press.pdf', 3),
(4, 'math-8-primary', 'MATH', 2, 'Matematika untuk SMP/MTs Kelas VIII', 'Mohammad Tohir, dkk. (Kemdikbud, 2022)', 'Buku siswa utama Kurikulum Merdeka untuk Matematika kelas VIII.', 'siswa', 'Math/Kelas 8/Matematika-BS-KLS-VIII-Baru.pdf', 1),
(5, 'math-8-sm1', 'MATH', 2, 'Matematika SMP Kelas 8 - Semester 1', 'Kemdikbud', 'Edisi cetak semester 1 untuk Matematika kelas VIII.', 'siswa', 'Math/Kelas 8/Kelas 8 Matematika BS Sem 1 press.pdf', 2),
(6, 'math-8-sm2', 'MATH', 2, 'Matematika SMP Kelas 8 - Semester 2', 'Kemdikbud', 'Edisi cetak semester 2 untuk Matematika kelas VIII.', 'siswa', 'Math/Kelas 8/Kelas 8 Matematika BS Sem 2 press.pdf', 3),
(7, 'math-9-primary', 'MATH', 3, 'Matematika untuk SMP/MTs Kelas IX', 'Yosep Dwi Kristanto, dkk. (Kemdikbud, 2022)', 'Buku siswa utama Kurikulum Merdeka untuk Matematika kelas IX.', 'siswa', 'Math/Kelas 9/Matematika_BS_KLS_IX.pdf', 1),
(8, 'math-9-press', 'MATH', 3, 'Matematika Kelas 9 - Edisi Cetak', 'Kemdikbud', 'Edisi cetak alternatif untuk Matematika kelas IX.', 'siswa', 'Math/Kelas 9/Kelas 9 MATEMATIKA BS press.pdf', 2),
(9, 'math-10-primary', 'MATH', 4, 'Matematika untuk SMA/MA/SMK Kelas X (Edisi Revisi)', 'Kemdikbud', 'Buku siswa utama Kurikulum Merdeka untuk Matematika kelas X.', 'siswa', 'Math/Kelas 10/Matematika_BS_KLS_X_Rev.pdf', 1),
(10, 'math-10-press', 'MATH', 4, 'Matematika Kelas X - Edisi Cetak', 'Kemdikbud', 'Edisi cetak alternatif untuk Matematika kelas X.', 'siswa', 'Math/Kelas 10/Kelas X Matematika BS press.pdf', 2),
(11, 'math-11-primary', 'MATH', 5, 'Matematika untuk SMA/SMK Kelas XI', 'Dicky Susanto, dkk. (Kemdikbud, 2021)', 'Buku siswa utama Kurikulum Merdeka untuk Matematika Umum kelas XI.', 'siswa', 'Math/Kelas 11/Matematika-BS-KLS-XI.pdf', 1),
(12, 'math-11-press', 'MATH', 5, 'Matematika Kelas XI - Edisi Cetak', 'Kemdikbud', 'Edisi cetak alternatif untuk Matematika kelas XI.', 'siswa', 'Math/Kelas 11/Matematika Kelas XI BS press.pdf', 2),
(13, 'math-11-lanjut', 'MATH', 5, 'Matematika Tingkat Lanjut Kelas XI', 'Kemdikbud', 'Buku pengayaan untuk siswa peminatan yang mengambil Matematika Tingkat Lanjut.', 'referensi', 'Math/Kelas 11/Matematika_BS_KLS_XI_TL_Rev.pdf', 3),
(14, 'math-12-primary', 'MATH', 6, 'Matematika untuk SMA/MA/SMK Kelas XII (Edisi Revisi)', 'Kemdikbud', 'Buku siswa utama Kurikulum Merdeka untuk Matematika Umum kelas XII.', 'siswa', 'Math/Kelas 12/Matematika_BS_KLS_XII_Rev.pdf', 1),
(15, 'math-12-press', 'MATH', 6, 'Matematika Kelas XII - Edisi Cetak', 'Kemdikbud', 'Edisi cetak alternatif untuk Matematika kelas XII.', 'siswa', 'Math/Kelas 12/Kelas XII Matematika BS press.pdf', 2),
(16, 'math-12-lanjut', 'MATH', 6, 'Matematika Lanjut Kelas XII', 'Kemdikbud', 'Buku pengayaan untuk siswa peminatan yang mengambil Matematika Lanjut.', 'referensi', 'Math/Kelas 12/Matematika-Lanjut-BS-KLS-XII.pdf', 3),
(17, 'math-12-tl-rev', 'MATH', 6, 'Matematika Tingkat Lanjut Kelas XII (Revisi)', 'Kemdikbud', 'Edisi revisi buku pengayaan Matematika Tingkat Lanjut kelas XII.', 'referensi', 'Math/Kelas 12/Matematika_BS_XII_TL_Rev.pdf', 4),
(18, 'math-sma-bigbook', 'MATH', NULL, 'Big Book Matematika SMA', 'Kemdikbud', 'Kumpulan rangkuman materi Matematika SMA lintas kelas -- referensi umum, tidak terikat satu kelas.', 'referensi', 'Math/Big-Book-matematika-SMA.pdf', 99);

-- --------------------------------------------------------

--
-- Table structure for table `book_installs`
--

CREATE TABLE `book_installs` (
  `id` int NOT NULL,
  `user_id` int NOT NULL,
  `book_id` int NOT NULL,
  `installed_at` datetime NOT NULL DEFAULT (now())
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `content_items`
--

CREATE TABLE `content_items` (
  `id` int NOT NULL,
  `title` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_type` varchar(30) COLLATE utf8mb4_unicode_ci NOT NULL,
  `video_path` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `thumbnail_url` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_published` tinyint(1) NOT NULL,
  `created_by_id` int NOT NULL,
  `created_at` datetime NOT NULL DEFAULT (now())
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `content_items`
--

INSERT INTO `content_items` (`id`, `title`, `description`, `content_type`, `video_path`, `thumbnail_url`, `is_published`, `created_by_id`, `created_at`) VALUES
(1, 'Pengenalan Bilangan Bulat', 'Video animasi pengantar operasi bilangan bulat untuk kelas 7.', 'video', 'kelas7-bilangan-bulat.mp4', '', 1, 3, '2026-07-19 13:57:09'),
(2, 'Membedah Teorema Pythagoras', 'Video pembuktian visual Teorema Pythagoras dan contoh penerapannya.', 'video', 'kelas8-pythagoras.mp4', '', 1, 3, '2026-07-19 13:57:09'),
(3, 'Trik Cepat Trigonometri Dasar', 'Video tips menghafal nilai trigonometri sudut istimewa.', 'video', 'kelas10-trigonometri.mp4', '', 1, 3, '2026-07-19 13:57:09'),
(4, 'Strategi Penalaran Umum UTBK', 'Video strategi mengerjakan soal penalaran umum UTBK dengan cepat dan tepat.', 'video', 'utbk-penalaran-umum.mp4', '', 1, 3, '2026-07-19 13:57:09'),
(5, 'Permutasi dan Kombinasi Tanpa Bingung', 'Video penjelasan perbedaan permutasi dan kombinasi dengan contoh soal kelas 12.', 'video', 'kelas12-permutasi-kombinasi.mp4', '', 1, 3, '2026-07-19 13:57:09');

-- --------------------------------------------------------

--
-- Table structure for table `courses`
--

CREATE TABLE `courses` (
  `id` int NOT NULL,
  `subject_id` int NOT NULL,
  `title` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `order` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `courses`
--

INSERT INTO `courses` (`id`, `subject_id`, `title`, `description`, `order`) VALUES
(1, 1, 'Operasi Hitung Bilangan Cacah', 'Penjumlahan, pengurangan, perkalian, dan pembagian bilangan cacah.', 1),
(2, 1, 'Pecahan, Desimal, dan Persen Dasar', 'Mengenal bentuk pecahan, desimal, dan persen serta operasinya.', 2),
(3, 2, 'Memahami Teks Bacaan dan Ide Pokok', 'Menentukan ide pokok dan makna kata dalam sebuah paragraf.', 1),
(4, 2, 'Kata Baku, Sinonim, dan Antonim', 'Mengenal penulisan kata baku serta sinonim dan antonim.', 2),
(5, 3, 'Makhluk Hidup dan Lingkungannya', 'Ciri-ciri makhluk hidup dan interaksinya dengan lingkungan.', 1),
(6, 3, 'Energi dan Perubahannya', 'Sumber energi, perubahan bentuk energi, dan perpindahan panas.', 2),
(7, 4, 'Aljabar dan Persamaan Linear Satu Variabel', 'Menyelesaikan bentuk aljabar dan persamaan linear satu variabel.', 1),
(8, 4, 'Bangun Datar dan Bangun Ruang', 'Menghitung luas, keliling, dan volume bangun datar dan ruang.', 2),
(9, 5, 'Teks Eksposisi dan Struktur Kalimat', 'Mengenal struktur dan ciri kebahasaan teks eksposisi.', 1),
(10, 5, 'Majas dan Unsur Intrinsik Cerita', 'Mengenal jenis majas dan unsur pembangun cerita.', 2),
(11, 6, 'Sistem Organ pada Manusia', 'Fungsi organ pada sistem peredaran darah, pernapasan, pencernaan, dan ekskresi.', 1),
(12, 6, 'Zat dan Perubahannya (Kimia Dasar)', 'Wujud zat, campuran, dan perubahan kimia sederhana.', 2),
(13, 7, 'Simple Present & Past Tense', 'Latihan penggunaan simple present dan simple past tense.', 1),
(14, 7, 'Reading Comprehension: Descriptive Text', 'Latihan memahami teks deskriptif berbahasa Inggris.', 2),
(15, 8, 'Fungsi & Persamaan Kuadrat', 'Akar persamaan, diskriminan, dan nilai ekstrem fungsi kuadrat.', 1),
(16, 8, 'Trigonometri Dasar', 'Nilai perbandingan trigonometri sudut istimewa.', 2),
(17, 9, 'Teks Argumentasi dan Karya Ilmiah', 'Struktur karya ilmiah dan ciri kalimat argumentasi.', 1),
(18, 9, 'Puisi dan Unsur Kebahasaan', 'Unsur pembangun puisi seperti diksi, rima, dan majas.', 2),
(19, 10, 'Reading: Narrative & Recount Text', 'Memahami teks recount berdasarkan pengalaman pribadi.', 1),
(20, 10, 'Grammar: Tenses & Conditional Sentences', 'Latihan penggunaan tenses lanjutan dan kalimat pengandaian.', 2),
(21, 11, 'Gerak Lurus dan Hukum Newton', 'Konsep gerak lurus beraturan dan hukum-hukum Newton.', 1),
(22, 11, 'Usaha, Energi, dan Momentum', 'Konsep usaha, energi kinetik, dan momentum benda.', 2),
(23, 12, 'Struktur Atom dan Sistem Periodik', 'Partikel penyusun atom dan sifat unsur dalam tabel periodik.', 1),
(24, 12, 'Reaksi Kimia dan Stoikiometri Dasar', 'Hukum kekekalan massa, penyetaraan reaksi, dan konsep mol.', 2),
(25, 13, 'Sel dan Struktur Jaringan', 'Organel sel dan jaringan pada tumbuhan.', 1),
(26, 13, 'Ekosistem dan Interaksi Makhluk Hidup', 'Komponen ekosistem dan pola interaksi antar makhluk hidup.', 2),
(27, 14, 'Latihan Penalaran Umum', 'Soal logika, deret, dan analogi bergaya UTBK.', 1),
(28, 15, 'Latihan Literasi Bahasa Indonesia', 'Soal pemahaman bacaan berbahasa Indonesia bergaya UTBK.', 1),
(29, 16, 'Latihan Literasi Bahasa Inggris', 'Soal pemahaman bacaan berbahasa Inggris bergaya UTBK.', 1),
(30, 17, 'Latihan Penalaran Matematika', 'Soal penalaran kuantitatif bergaya UTBK.', 1);

-- --------------------------------------------------------

--
-- Table structure for table `education_levels`
--

CREATE TABLE `education_levels` (
  `id` int NOT NULL,
  `code` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `order` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `education_levels`
--

INSERT INTO `education_levels` (`id`, `code`, `name`, `description`, `order`) VALUES
(1, 'SD', 'SD', 'Latihan soal untuk persiapan UAS siswa Sekolah Dasar.', 1),
(2, 'SMP', 'SMP', 'Latihan soal untuk persiapan UAS siswa Sekolah Menengah Pertama.', 2),
(3, 'SMA', 'SMA/MA/SMK', 'Latihan soal untuk persiapan UAS siswa SMA/MA/SMK.', 3),
(4, 'UTBK', 'UTBK', 'Latihan subtes UTBK untuk persiapan masuk perguruan tinggi.', 4);

-- --------------------------------------------------------

--
-- Table structure for table `math_grades`
--

CREATE TABLE `math_grades` (
  `id` int NOT NULL,
  `code` varchar(10) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `order` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `math_grades`
--

INSERT INTO `math_grades` (`id`, `code`, `name`, `order`) VALUES
(1, '7', 'Kelas 7', 1),
(2, '8', 'Kelas 8', 2),
(3, '9', 'Kelas 9', 3),
(4, '10', 'Kelas 10', 4),
(5, '11', 'Kelas 11', 5),
(6, '12', 'Kelas 12', 6);

-- --------------------------------------------------------

--
-- Table structure for table `math_problems`
--

CREATE TABLE `math_problems` (
  `id` int NOT NULL,
  `topic_id` int NOT NULL,
  `prompt` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `solution_steps` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `final_answer` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `order` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `math_problems`
--

INSERT INTO `math_problems` (`id`, `topic_id`, `prompt`, `solution_steps`, `final_answer`, `order`) VALUES
(217, 1, 'Suhu di Puncak Jaya adalah -5°C. Jika suhu naik 12°C, berapa suhu sekarang?', 'Suhu awal = -5°C\nKenaikan suhu = +12°C\nSuhu akhir = -5 + 12\n-5 + 12 = 7', '7°C', 0),
(218, 1, 'Hitunglah hasil dari -8 - (-15) + 3.', '-8 - (-15) = -8 + 15 = 7 (mengurangi bilangan negatif sama dengan menambah lawannya)\n7 + 3 = 10', '10', 1),
(219, 1, 'Hasil dari (-6) x 4 : (-3) adalah...', '(-6) x 4 = -24 (positif dikali negatif menghasilkan negatif)\n-24 : (-3) = 8 (negatif dibagi negatif menghasilkan positif)', '8', 2),
(220, 2, 'Sederhanakan bentuk aljabar berikut: 5x + 3y - 2x + 7y', 'Kelompokkan suku sejenis: (5x - 2x) + (3y + 7y)\n5x - 2x = 3x\n3y + 7y = 10y\nHasil: 3x + 10y', '3x + 10y', 0),
(221, 2, 'Jabarkan bentuk aljabar: 4(2x - 3)', 'Gunakan sifat distributif: 4(2x-3) = 4(2x) - 4(3)\n4(2x) = 8x\n4(3) = 12\nHasil: 8x - 12', '8x - 12', 1),
(222, 2, 'Jabarkan dan sederhanakan: (x + 2)(x + 5)', 'Gunakan sifat distributif: (x+2)(x+5) = x.x + x.5 + 2.x + 2.5\n= x² + 5x + 2x + 10\nGabungkan suku sejenis: 5x + 2x = 7x\nHasil: x² + 7x + 10', 'x² + 7x + 10', 2),
(223, 3, 'Perbandingan kelereng Andi dan Budi adalah 3:5. Jika jumlah kelereng mereka 64, berapa kelereng Andi?', 'Total bagian = 3 + 5 = 8 bagian\nNilai 1 bagian = 64 ÷ 8 = 8\nKelereng Andi = 3 x 8 = 24', '24 kelereng', 0),
(224, 3, 'Sebuah peta berskala 1:2.000.000. Jika jarak dua kota pada peta 4 cm, berapa jarak sebenarnya?', 'Jarak sebenarnya = jarak pada peta x penyebut skala\n= 4 cm x 2.000.000 = 8.000.000 cm\nUbah ke km: 8.000.000 cm = 80 km', '80 km', 1),
(225, 3, 'Untuk 6 gelas jus dibutuhkan 4 buah jeruk. Berapa jeruk dibutuhkan untuk 15 gelas jus?', 'Rasio jeruk:gelas = 4:6 = 2:3\nPerbandingan senilai: 2/3 = x/15\nx = (2 x 15)/3 = 30/3\nx = 10', '10 buah jeruk', 2),
(226, 4, 'Sebuah segitiga siku-siku memiliki sisi tegak 6 cm dan 8 cm. Berapa panjang sisi miringnya?', 'c² = a² + b²\nc² = 6² + 8² = 36 + 64 = 100\nc = √100 = 10', '10 cm', 0),
(227, 4, 'Tangga sepanjang 13 m disandarkan pada tembok. Jarak kaki tangga ke tembok 5 m. Berapa tinggi tangga menyentuh tembok?', 'c = 13 m (sisi miring), a = 5 m\nb² = c² - a² = 13² - 5² = 169 - 25 = 144\nb = √144 = 12', '12 m', 1),
(228, 4, 'Apakah segitiga dengan sisi 9 cm, 12 cm, dan 15 cm merupakan segitiga siku-siku?', 'Sisi terpanjang 15 sebagai c, sisi lain a=9, b=12\na² + b² = 9² + 12² = 81 + 144 = 225\nc² = 15² = 225\nKarena a²+b² = c² (225=225), segitiga tersebut siku-siku', 'Ya, siku-siku (tripel Pythagoras 9-12-15)', 2),
(229, 5, 'Selesaikan persamaan: 3x + 7 = 22', '3x + 7 = 22\nKurangi kedua ruas dengan 7: 3x = 15\nBagi kedua ruas dengan 3: x = 5', 'x = 5', 0),
(230, 5, 'Selesaikan persamaan: 5x - 4 = 2x + 11', '5x - 4 = 2x + 11\nKurangi 2x dari kedua ruas: 3x - 4 = 11\nTambah 4 ke kedua ruas: 3x = 15\nBagi 3: x = 5', 'x = 5', 1),
(231, 5, 'Keliling persegi panjang 34 cm. Panjangnya 3 cm lebih dari lebarnya. Tentukan lebarnya.', 'Misal lebar = x, panjang = x + 3\nKeliling = 2(p+l) = 2(x+3+x) = 34\n2(2x+3) = 34 → 4x + 6 = 34\n4x = 28 → x = 7', 'Lebar = 7 cm', 2),
(232, 6, 'Tentukan gradien garis yang melalui titik (2,3) dan (6,11).', 'm = (y2-y1)/(x2-x1)\nm = (11-3)/(6-2) = 8/4\nm = 2', 'm = 2', 0),
(233, 6, 'Tentukan persamaan garis melalui titik (1,4) dengan gradien 3.', 'y - y1 = m(x - x1)\ny - 4 = 3(x - 1)\ny - 4 = 3x - 3\ny = 3x + 1', 'y = 3x + 1', 1),
(234, 6, 'Diketahui garis y = 2x + 5. Tentukan titik potong dengan sumbu x dan sumbu y.', 'Titik potong sumbu y: x=0 → y = 2(0)+5 = 5, titik (0,5)\nTitik potong sumbu x: y=0 → 0 = 2x+5\n2x = -5 → x = -2,5, titik (-2,5, 0)', '(0,5) dan (-2,5, 0)', 2),
(235, 7, 'Selesaikan dengan eliminasi: 2x + y = 10 dan x - y = 2', '2x + y = 10 ...(1)\nx - y = 2 ...(2)\nJumlahkan (1)+(2): 3x = 12 → x = 4\nSubstitusi ke (2): 4 - y = 2 → y = 2', 'x = 4, y = 2', 0),
(236, 7, 'Selesaikan dengan substitusi: y = x + 3 dan 2x + y = 15', 'Substitusi y=x+3 ke persamaan kedua: 2x + (x+3) = 15\n3x + 3 = 15 → 3x = 12 → x = 4\ny = x + 3 = 4 + 3 = 7', 'x = 4, y = 7', 1),
(237, 7, 'Harga 2 buku + 3 pensil = Rp16.000. Harga 4 buku + 1 pensil = Rp22.000. Tentukan harga 1 buku.', 'Misal buku=x, pensil=y: 2x+3y=16000 ...(1), 4x+y=22000 ...(2)\nKalikan (2) dengan 3: 12x+3y=66000 ...(3)\n(3)-(1): 10x = 50000\nx = 5000', 'Harga 1 buku = Rp5.000', 2),
(238, 8, 'Tabung berjari-jari 7 cm dan tinggi 10 cm. Hitung volumenya (π=22/7).', 'Volume = π r² t\n= 22/7 x 7² x 10 = 22/7 x 49 x 10\n= 22 x 7 x 10 = 1540', '1.540 cm³', 0),
(239, 8, 'Kerucut berjari-jari alas 6 cm dan tinggi 14 cm. Hitung volumenya (π=22/7).', 'Volume = (1/3) π r² t\n= (1/3) x 22/7 x 36 x 14\n= (1/3) x 22 x 36 x 2 = (1/3) x 1584', '528 cm³', 1),
(240, 8, 'Bola berjari-jari 21 cm. Hitung volumenya (π=22/7).', 'Volume = (4/3) π r³\n21³ = 9261\n22/7 x 9261 = 29106\n(4/3) x 29106 = 38808', '38.808 cm³', 2),
(241, 9, 'Sebuah dadu dilempar sekali. Berapa peluang muncul mata dadu genap?', 'S = {1,2,3,4,5,6}, n(S)=6\nA = mata dadu genap = {2,4,6}, n(A)=3\nP(A) = 3/6 = 1/2', '1/2', 0),
(242, 9, 'Kotak berisi 4 bola merah dan 6 bola putih. Diambil satu bola acak. Peluang terambil bola merah?', 'Total bola = 10, n(S)=10\nn(A) = bola merah = 4\nP(A) = 4/10 = 2/5', '2/5', 1),
(243, 9, 'Sebuah koin dilempar 50 kali. Berapa frekuensi harapan muncul sisi angka?', 'P(angka) = 1/2\nFrekuensi Harapan = P(A) x banyak percobaan\n= 1/2 x 50 = 25', '25 kali', 2),
(244, 10, 'Sederhanakan: 2³ x 2⁴', 'Gunakan a^m x a^n = a^(m+n)\n2³ x 2⁴ = 2^(3+4) = 2⁷\n2⁷ = 128', '128', 0),
(245, 10, 'Sederhanakan: (3²)³', 'Gunakan (a^m)^n = a^(mn)\n(3²)³ = 3^(2x3) = 3⁶\n3⁶ = 729', '729', 1),
(246, 10, 'Sederhanakan bentuk akar: √12 + √27', '√12 = √(4x3) = 2√3\n√27 = √(9x3) = 3√3\n2√3 + 3√3 = 5√3', '5√3', 2),
(247, 11, 'Pada segitiga siku-siku, sisi depan sudut θ=6, sisi miring=10, sisi samping=8. Tentukan sin θ dan cos θ.', 'sin θ = depan/miring = 6/10 = 3/5\ncos θ = samping/miring = 8/10 = 4/5', 'sin θ = 3/5, cos θ = 4/5', 0),
(248, 11, 'Tiang setinggi 12 m membentuk sudut elevasi 30° dari titik pengamatan. Berapa jarak titik pengamatan ke kaki tiang (tan 30° ≈ 0,577)?', 'tan θ = tinggi/jarak\ntan 30° = 12/jarak\njarak = 12/0,577 ≈ 20,8', '≈ 20,8 m', 1),
(249, 11, 'Tentukan nilai dari sin 30° + cos 60°.', 'sin 30° = 1/2 (sudut istimewa)\ncos 60° = 1/2 (sudut istimewa)\n1/2 + 1/2 = 1', '1', 2),
(250, 12, 'Tentukan suku ke-10 dari barisan aritmetika 3, 7, 11, 15, ...', 'a=3, b=7-3=4\nUn = a + (n-1)b\nU10 = 3 + (10-1)(4) = 3 + 36 = 39', '39', 0),
(251, 12, 'Tentukan jumlah 20 suku pertama deret aritmetika 2 + 5 + 8 + 11 + ...', 'a=2, b=3, n=20\nSn = n/2 (2a + (n-1)b)\nS20 = 10(4 + 57) = 10 x 61 = 610', '610', 1),
(252, 12, 'Tentukan suku ke-6 dari barisan geometri 2, 6, 18, 54, ...', 'a=2, r=6/2=3\nUn = a.r^(n-1)\nU6 = 2.3^5 = 2 x 243 = 486', '486', 2),
(253, 13, 'Diketahui f(x) = 2x + 3 dan g(x) = x². Tentukan (f∘g)(x).', '(f∘g)(x) = f(g(x)) = f(x²)\n= 2(x²) + 3', '2x² + 3', 0),
(254, 13, 'Diketahui f(x) = 3x - 6. Tentukan f⁻¹(x).', 'Misal y = 3x - 6\nTukar x dan y: x = 3y - 6\n3y = x + 6 → y = (x+6)/3', 'f⁻¹(x) = (x + 6)/3', 1),
(255, 13, 'Diketahui f(x) = x + 4 dan g(x) = 2x - 1. Tentukan (g∘f)(3).', 'f(3) = 3 + 4 = 7\n(g∘f)(3) = g(f(3)) = g(7)\ng(7) = 2(7) - 1 = 13', '13', 2),
(256, 14, 'Tentukan persamaan lingkaran dengan pusat (2,-3) dan jari-jari 5.', '(x-a)² + (y-b)² = r²\n(x-2)² + (y-(-3))² = 5²\n(x-2)² + (y+3)² = 25', '(x-2)² + (y+3)² = 25', 0),
(257, 14, 'Tentukan pusat dan jari-jari lingkaran x² + y² = 49.', 'Bandingkan dengan x²+y²=r²\nr² = 49 → r = 7\nPusat = (0,0)', 'Pusat (0,0), jari-jari 7', 1),
(258, 14, 'Lingkaran berpusat di (1,2) melalui titik (4,6). Tentukan persamaannya.', 'r = √((4-1)² + (6-2)²) = √(9+16) = √25 = 5\nPersamaan: (x-1)² + (y-2)² = 5²', '(x-1)² + (y-2)² = 25', 2),
(259, 15, 'Koefisien korelasi jam belajar dan nilai ujian adalah r=0,85. Apa artinya?', '|r|=0,85 mendekati 1 → hubungan sangat kuat\nTanda positif → hubungan searah', 'Hubungan positif yang kuat antara jam belajar dan nilai ujian', 0),
(260, 15, 'Koefisien korelasi dua variabel adalah r=-0,9. Apa yang dapat disimpulkan?', '|r|=0,9 mendekati 1 → hubungan sangat kuat\nTanda negatif → hubungan berlawanan arah', 'Hubungan negatif yang kuat (berbanding terbalik)', 1),
(261, 15, 'Jika r=0,6, berapa koefisien determinasinya dalam persen?', 'Koefisien determinasi = r²\n= 0,6² = 0,36\n0,36 x 100% = 36%', '36%', 2),
(262, 16, 'Tabungan Rp2.000.000 dengan bunga tunggal 5% per tahun. Berapa bunga setelah 3 tahun?', 'Bn = M x i x n\n= 2.000.000 x 0,05 x 3\n= 300.000', 'Rp300.000', 0),
(263, 16, 'Modal Rp1.000.000 dengan bunga majemuk 10% per tahun. Berapa modal akhir setelah 2 tahun?', 'Mn = M(1+i)^n\n= 1.000.000 (1,1)²\n= 1.000.000 x 1,21 = 1.210.000', 'Rp1.210.000', 1),
(264, 16, 'Modal Rp5.000.000 dengan bunga tunggal 8% per tahun. Modal akhir setelah 6 bulan?', 'n = 0,5 tahun\nMn = M(1 + i.n) = 5.000.000(1 + 0,08x0,5)\n= 5.000.000 x 1,04 = 5.200.000', 'Rp5.200.000', 2),
(265, 17, 'Dari 5 orang, dipilih ketua dan sekretaris (urutan diperhatikan). Berapa cara?', 'Permutasi karena urutan/jabatan diperhatikan\nP(5,2) = 5!/(5-2)! = 5!/3!\n= 5 x 4 = 20', '20 cara', 0),
(266, 17, 'Dari 8 pemain, dipilih 3 orang mewakili tim (urutan tidak diperhatikan). Berapa cara?', 'Kombinasi karena urutan tidak diperhatikan\nC(8,3) = 8!/(3!x5!) = (8x7x6)/(3x2x1)\n= 336/6 = 56', '56 cara', 1),
(267, 17, 'Plat nomor terdiri 2 huruf (26 pilihan, boleh berulang) + 3 angka (10 pilihan, boleh berulang). Berapa kemungkinan plat nomor?', 'Aturan pengisian tempat: kalikan semua pilihan\n26 x 26 x 10 x 10 x 10\n= 676 x 1000 = 676.000', '676.000 plat nomor', 2),
(268, 18, 'Dadu dilempar sekali. Peluang muncul mata dadu 2 atau 5 (saling lepas)?', 'P(2)=1/6, P(5)=1/6\nSaling lepas: P(2 atau 5) = P(2)+P(5)\n= 1/6 + 1/6 = 1/3', '1/3', 0),
(269, 18, 'Dua koin dilempar bersamaan. Peluang muncul gambar pada koin 1 DAN angka pada koin 2 (saling bebas)?', 'P(gambar koin1) = 1/2, P(angka koin2) = 1/2\nSaling bebas: P(A∩B) = P(A) x P(B)\n= 1/2 x 1/2 = 1/4', '1/4', 1),
(270, 18, 'Dari 52 kartu bridge, peluang terambil kartu As atau Hati (tidak saling lepas)?', 'P(As)=4/52, P(Hati)=13/52, P(As∩Hati)=1/52 (As Hati)\nP(As atau Hati) = P(As)+P(Hati)-P(As∩Hati)\n= 4/52+13/52-1/52 = 16/52 = 4/13', '4/13', 2);

-- --------------------------------------------------------

--
-- Table structure for table `math_topics`
--

CREATE TABLE `math_topics` (
  `id` int NOT NULL,
  `grade_id` int NOT NULL,
  `title` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `chapter_label` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `summary` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `formula` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `order` int NOT NULL,
  `book_id` int DEFAULT NULL,
  `source_excerpt` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `source_page` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT ''
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `math_topics`
--

INSERT INTO `math_topics` (`id`, `grade_id`, `title`, `chapter_label`, `summary`, `formula`, `order`, `book_id`, `source_excerpt`, `source_page`) VALUES
(1, 1, 'Operasi Hitung Bilangan Bulat', 'Bab 1 - Bilangan Bulat', 'Aturan menjumlahkan, mengurangkan, mengalikan, dan membagi bilangan bulat positif, negatif, dan nol.', 'a + (-b) = a - b\na - (-b) = a + b\n(+)x(+)=(+), (-)x(-)=(+), (+)x(-)=(-)\n(+):(+)=(+), (-):(-)=(+), (+):(-)=(-)', 1, 1, 'Garis bilangan adalah garis yang berisi titik-titik di mana titik tersebut mewakili bilangan tertentu. Garis bilangan juga dapat membantu dalam membandingkan dan melakukan operasi hitung khususnya penjumlahan dan pengurangan bilangan bulat positif. Sisi sebelah kiri dan kanan garis bilangan dibuat seperti tanda panah, hal ini berarti garis bilangan panjangnya tidak terhingga.', 'hal. 5'),
(2, 1, 'Operasi Bentuk Aljabar', 'Bab 4 - Bentuk Aljabar', 'Menyederhanakan bentuk aljabar dengan menjumlahkan suku sejenis, dan mengalikan bentuk aljabar dengan sifat distributif.', 'Suku sejenis: ax + bx = (a+b)x\nSifat distributif: a(b+c) = ab + ac\n(a+b)(c+d) = ac + ad + bc + bd', 2, 1, 'Suku sejenis adalah suku yang memiliki variabel yang sama atau suku konstanta dalam bentuk aljabar. Penjumlahan dan pengurangan suku-suku sejenis ini dapat kalian lakukan dengan menggunakan sifat distributif dengan mengubah bentuk jabaran ke bentuk faktor, seperti contoh berikut: 5x + 7x = (5 + 7)x = 12x, dan 15n − 2n = (15 − 2)n = 13n.', 'hal. 141'),
(3, 1, 'Rasio dan Skala', 'Bab 3 - Rasio', 'Rasio membandingkan dua besaran sejenis; skala adalah rasio antara ukuran gambar/peta dengan ukuran sebenarnya.', 'Rasio a:b = a/b\nSkala = Ukuran pada peta : Ukuran sebenarnya\nUkuran sebenarnya = Ukuran pada peta ÷ Skala', 3, 1, 'Perbandingan banyak gelas berisi susu dengan banyak gelas berisi cokelat dapat ditulis 4 : 6 yang disederhanakan menjadi 2 : 3. Perhatikan bahwa tanda (:) bukan berarti pembagian. Perbandingan banyak gelas berisi susu terhadap banyak gelas berisi cokelat inilah yang disebut sebagai rasio.', 'hal. 89'),
(4, 2, 'Teorema Pythagoras', 'Bab 2 - Teorema Pythagoras', 'Pada segitiga siku-siku, kuadrat sisi miring (hipotenusa) sama dengan jumlah kuadrat dua sisi lainnya.', 'c² = a² + b² (c = sisi miring)\na = √(c² - b²)\nb = √(c² - a²)', 1, 4, 'Jembatan Kanor-Rengel melintasi Bengawan Solo dan menghubungkan Kecamatan Kanor dengan Kecamatan Rengel. Bahan utama jembatan ini terbuat dari baja dan struktur utamanya adalah segitiga siku-siku. Ilustrasi ini menunjukkan penerapan teorema Pythagoras dalam kehidupan sehari-hari, paling sering digunakan dalam konstruksi bangunan, baik jembatan maupun rumah.', 'hal. 46'),
(5, 2, 'Persamaan Linear Satu Variabel', 'Bab 3 - Persamaan Linier Satu Variabel', 'Persamaan dengan satu variabel berpangkat satu, diselesaikan dengan menjaga kesetaraan kedua ruas.', 'ax + b = c  →  x = (c - b) / a', 2, 4, 'Variabel adalah huruf atau simbol yang digunakan untuk menyatakan suatu besaran atau nilai yang tidak diketahui dan nilainya dapat berubah. Koefisien adalah bilangan yang mewakili pengali variabel. Konstanta adalah bilangan yang memiliki nilai tetap.', 'hal. 101'),
(6, 2, 'Persamaan Garis Lurus', 'Bab 5 - Persamaan Garis Lurus', 'Persamaan garis lurus berbentuk y = mx + c, dengan m = gradien dan c = titik potong sumbu y.', 'y = mx + c\nGradien dua titik: m = (y2-y1)/(x2-x1)\nGaris melalui satu titik: y - y1 = m(x - x1)', 3, 4, 'Suatu perusahaan diizinkan untuk mengurangi nilai aset mereka. Depresiasi garis lurus adalah istilah akuntansi untuk praktik ini. CV. Spirit 45 menghabiskan Rp360.000.000,00 untuk sebuah truk baru. Nilai truk akan turun Rp12.000.000,00 setiap tahun. Harga kendaraan dinyatakan dalam persamaan penyusutan y = 360.000.000 − 12.000.000x, dengan x adalah umur truk dalam tahun.', 'hal. 211'),
(7, 3, 'Sistem Persamaan Linear Dua Variabel', 'Bab 1 - SPLDV', 'Sistem dua persamaan linear dua variabel, diselesaikan dengan metode substitusi, eliminasi, atau campuran.', 'Eliminasi: samakan koefisien salah satu variabel, jumlahkan/kurangkan kedua persamaan\nSubstitusi: nyatakan satu variabel dalam variabel lain', 1, 7, 'Dalam kehidupan sehari-hari, kita selalu menggunakan energi listrik misalnya untuk sumber penerangan dan penghasil gerak. Panel surya merupakan salah satu sumber energi listrik. Sistem persamaan linear dua variabel dapat digunakan untuk memodelkan dan memecahkan permasalahan kontekstual yang berkaitan dengan perdagangan, investasi, dan kecepatan.', 'hal. 2'),
(8, 3, 'Volume Tabung, Kerucut, dan Bola', 'Bab 2 - Bangun Ruang Sisi Lengkung', 'Menghitung volume bangun ruang sisi lengkung menggunakan konstanta π.', 'Volume Tabung = π r² t\nVolume Kerucut = (1/3) π r² t\nVolume Bola = (4/3) π r³', 2, 7, 'Sifat 2.13 Volume Tabung: Jika diketahui sebuah tabung memiliki jari-jari alas r dan tinggi t, maka volume tabung tersebut dapat dicari dengan rumus Volume Tabung = Luas Alas × Tinggi = πr²t.', 'hal. 112'),
(9, 3, 'Peluang Kejadian', 'Bab 4 - Peluang dan Pemilihan Sampel', 'Peluang suatu kejadian adalah perbandingan banyak kejadian yang diharapkan dengan banyak seluruh kejadian yang mungkin.', 'P(A) = n(A) / n(S)\n0 ≤ P(A) ≤ 1\nFrekuensi Harapan = P(A) x banyak percobaan', 3, 7, 'Banyak anggota ruang sampel disimbolkan dengan n(S). Sebagai contoh, ruang sampel dari percobaan pelemparan dua koin memiliki 4 anggota, sehingga ruang sampel di contoh tersebut memiliki banyak anggota n(S) = 4.', 'hal. 223'),
(10, 4, 'Eksponen dan Bentuk Akar', 'Bab 1 - Eksponen', 'Aturan pangkat (eksponen) dan operasi bentuk akar.', 'a^m x a^n = a^(m+n)\na^m / a^n = a^(m-n)\n(a^m)^n = a^(mn)\n√a x √b = √(ab)', 1, 9, 'Perkalian berulang adalah perkalian yang dilakukan secara berulang dengan faktor yang sama. Misalnya, 2×2×2×2×2×2 ditulis dengan 2⁶, dan 5×5×5×5×5×5×5×5 ditulis dengan 5⁸. Eksponen merupakan konsep matematika yang ada di sekitar kita dan sangat bermanfaat bagi pemecahan masalah manusia.', 'hal. 4'),
(11, 4, 'Perbandingan Trigonometri', 'Bab 3 - Perbandingan Trigonometri', 'Perbandingan sisi-sisi pada segitiga siku-siku terhadap salah satu sudutnya.', 'sin θ = depan/miring\ncos θ = samping/miring\ntan θ = depan/samping = sin θ/cos θ', 2, 9, 'Panjang garis keliling bumi adalah 40.030 km. Tahukah kamu kalau 2.000 tahun yang lalu seorang matematikawan telah menemukan perkiraan bilangan yang sama? Bayangan dan perbandingan sudut bayangan telah terbukti bermanfaat dalam kisah Eratosthenes mengukur keliling bumi menggunakan konsep perbandingan trigonometri.', 'hal. 75'),
(12, 4, 'Barisan dan Deret', 'Bab 2 - Barisan dan Deret', 'Barisan aritmetika memiliki beda tetap; barisan geometri memiliki rasio tetap.', 'Barisan Aritmetika: Un = a + (n-1)b\nDeret Aritmetika: Sn = n/2 (2a + (n-1)b)\nBarisan Geometri: Un = a.r^(n-1)', 3, 9, 'Barisan dan deret sangat erat kaitannya dengan konsep pola bilangan yang telah kamu pelajari pada jenjang SMP. Penerapan barisan dan deret sangat mudah ditemui dalam kehidupan sehari-hari, seperti menghitung susunan kursi, mempelajari pembelahan bakteri, menentukan panjang lintasan bola yang dipantulkan, hingga menghitung bunga uang.', 'hal. 37'),
(13, 5, 'Komposisi Fungsi dan Fungsi Invers', 'Bab 1 - Komposisi Fungsi dan Fungsi Invers', 'Komposisi fungsi menggabungkan dua fungsi menjadi satu; fungsi invers adalah kebalikan dari suatu fungsi.', '(f∘g)(x) = f(g(x))\nJika y = f(x), tukar x dan y lalu selesaikan untuk y untuk mendapat f⁻¹(x)', 1, 11, 'Fungsi merupakan suatu relasi yang menghubungkan satu anggota dari suatu himpunan tepat ke satu anggota di himpunan yang lain. Fungsi adalah relasi yang lebih spesifik. Fungsi biasa dinyatakan dalam bentuk f(x) = y, di mana f merupakan fungsi, x merupakan variabel masukan (input), dan y adalah variabel keluaran (output).', 'hal. 4'),
(14, 5, 'Persamaan Lingkaran', 'Bab 2 - Lingkaran', 'Persamaan lingkaran dengan pusat (a,b) dan jari-jari r.', '(x-a)² + (y-b)² = r²\nPusat (0,0): x² + y² = r²', 2, 11, 'Sudut pusat adalah sudut yang titik sudutnya terletak pada pusat lingkaran dan kaki-kaki sudutnya adalah jari-jari lingkaran. Sudut keliling adalah sudut yang titik sudutnya terletak pada lingkaran dan kaki-kakinya berupa tali busur -- yaitu ruas garis yang menghubungkan dua titik pada lingkaran.', 'hal. 50'),
(15, 5, 'Analisis Korelasi dan Regresi', 'Bab 3 - Statistika', 'Koefisien korelasi (r) mengukur kekuatan hubungan antar dua variabel, bernilai antara -1 dan 1.', '-1 ≤ r ≤ 1\nr mendekati ±1: hubungan kuat, r mendekati 0: hubungan lemah\nKoefisien determinasi = r²', 3, 11, 'Suatu korelasi memiliki suatu standar nilai tingkat korelasi. Nilai ini merupakan ukuran deskriptif numerik dari korelasi yang disebut koefisien korelasi. Koefisien ini akan memberikan informasi arah tren data dan sekaligus tingkat korelasinya apakah kuat, sedang, atau lemah.', 'hal. 110'),
(16, 6, 'Bunga Tunggal dan Bunga Majemuk', 'Bab 2 - Investasi dan Pinjaman', 'Bunga tunggal dihitung dari modal awal tetap; bunga majemuk dihitung dari modal yang terus bertambah.', 'Bunga Tunggal: Bn = M x i x n\nModal Akhir Tunggal: Mn = M(1 + i.n)\nModal Akhir Majemuk: Mn = M(1+i)^n', 1, 14, 'Koperasi simpan pinjam biasanya menggunakan bunga tunggal sebagai metode dalam transaksi pembiayaan. Bunga tunggal merupakan imbalan yang diberikan oleh koperasi kepada nasabah dalam periode tertentu secara tunggal. Suku bunga dapat diartikan sebagai balas jasa yang diberikan nasabah kepada bank atas peminjaman uang dari bank, atau balas jasa yang diberikan pihak bank kepada nasabah atas penyimpanan uang di bank.', 'hal. 37'),
(17, 6, 'Permutasi dan Kombinasi', 'Bab 3 - Kaidah Pencacahan', 'Permutasi memperhatikan urutan, kombinasi tidak memperhatikan urutan.', 'Permutasi: P(n,r) = n!/(n-r)!\nKombinasi: C(n,r) = n!/(r!(n-r)!)', 2, 14, 'Menjelang pergantian kepengurusan OSIS SMA Semangat 45, akan dibentuk panitia inti sebanyak 4 orang dari 9 calon. Karena susunan tidak diperhatikan dari orang yang dipilih, digunakan formula kombinasi: C(n,r) = n!/(r!(n−r)!), sehingga C(9,4) = 9!/(4!·5!) = 126 cara.', 'hal. 126'),
(18, 6, 'Peluang Kejadian Majemuk', 'Bab 4 - Peluang', 'Peluang gabungan dua kejadian atau lebih, termasuk kejadian saling lepas dan saling bebas.', 'Saling Lepas: P(A∪B) = P(A) + P(B)\nTidak Saling Lepas: P(A∪B) = P(A) + P(B) - P(A∩B)\nSaling Bebas: P(A∩B) = P(A) x P(B)', 3, 14, 'Blaise Pascal menulis beberapa karya tentang matematika, termasuk teori peluang. Masalah perjudian memotivasi pengembangan teori peluang. Pada tahun 1654, ia meneliti masalah peluang bersama Pierre de Fermat, matematikawan terkenal lainnya, dan menemukan bahwa sistem permainan tidak akan pernah berpihak pada penjudi.', 'hal. 127');

-- --------------------------------------------------------

--
-- Table structure for table `questions`
--

CREATE TABLE `questions` (
  `id` int NOT NULL,
  `course_id` int NOT NULL,
  `prompt` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `option_a` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `option_b` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `option_c` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `option_d` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `option_e` varchar(500) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `correct_option` enum('A','B','C','D','E') COLLATE utf8mb4_unicode_ci NOT NULL,
  `explanation` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `order` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `questions`
--

INSERT INTO `questions` (`id`, `course_id`, `prompt`, `option_a`, `option_b`, `option_c`, `option_d`, `option_e`, `correct_option`, `explanation`, `order`) VALUES
(901, 1, 'Hasil dari 248 + 356 - 129 adalah...', '465', '475', '485', '495', NULL, 'B', '248 + 356 = 604, kemudian 604 - 129 = 475.', 0),
(902, 1, 'Hasil dari 24 x 15 adalah...', '320', '340', '360', '380', NULL, 'C', '24 x 15 = 24 x 10 + 24 x 5 = 240 + 120 = 360.', 1),
(903, 1, '144 : 12 = ...', '10', '11', '12', '13', NULL, 'C', '12 x 12 = 144, sehingga 144 : 12 = 12.', 2),
(904, 1, 'Bilangan yang tepat untuk melengkapi 7 x ... = 63 adalah...', '7', '8', '9', '10', NULL, 'C', '7 x 9 = 63.', 3),
(905, 1, 'Hasil dari 500 - (125 + 175) adalah...', '150', '175', '200', '225', NULL, 'C', '125 + 175 = 300, sehingga 500 - 300 = 200.', 4),
(906, 2, 'Bentuk desimal dari 3/4 adalah...', '0,25', '0,5', '0,75', '0,8', NULL, 'C', '3 dibagi 4 sama dengan 0,75.', 0),
(907, 2, '1/2 + 1/4 = ...', '1/4', '2/4', '3/4', '4/4', NULL, 'C', '1/2 disamakan menjadi 2/4, lalu 2/4 + 1/4 = 3/4.', 1),
(908, 2, '25% dari 200 adalah...', '25', '50', '75', '100', NULL, 'B', '25/100 x 200 = 50.', 2),
(909, 2, 'Pecahan 6/8 jika disederhanakan menjadi...', '1/2', '2/3', '3/4', '4/5', NULL, 'C', '6 dan 8 sama-sama dibagi 2, menjadi 3/4.', 3),
(910, 2, 'Urutan pecahan dari yang terkecil adalah...', '1/4, 1/2, 3/4', '1/2, 1/4, 3/4', '3/4, 1/2, 1/4', '1/4, 3/4, 1/2', NULL, 'A', 'Semakin besar penyebut pada pembilang sama, semakin kecil nilai pecahannya: 1/4 < 1/2 < 3/4.', 4),
(911, 3, '\"Hutan memiliki peran penting bagi kehidupan. Hutan menghasilkan oksigen, menyerap air hujan, dan menjadi tempat tinggal berbagai hewan. Jika hutan rusak, banyak makhluk hidup akan kehilangan tempat tinggal dan bencana seperti banjir dapat terjadi. Oleh karena itu, kita harus menjaga kelestarian hutan.\" Ide pokok paragraf tersebut adalah...', 'Hutan menghasilkan oksigen', 'Pentingnya menjaga kelestarian hutan', 'Hewan tinggal di hutan', 'Banjir disebabkan hutan rusak', NULL, 'B', 'Seluruh kalimat dalam paragraf mendukung gagasan utama tentang pentingnya menjaga kelestarian hutan.', 0),
(912, 3, 'Berdasarkan paragraf tersebut, akibat jika hutan rusak adalah...', 'Udara menjadi lebih sejuk', 'Hewan kehilangan tempat tinggal dan terjadi banjir', 'Oksigen bertambah banyak', 'Air hujan berkurang', NULL, 'B', 'Paragraf menyebutkan bahwa hutan yang rusak membuat makhluk hidup kehilangan tempat tinggal dan dapat menyebabkan banjir.', 1),
(913, 3, 'Sinonim kata \"kelestarian\" adalah...', 'kerusakan', 'keberlanjutan', 'kepunahan', 'perubahan', NULL, 'B', '\"Kelestarian\" berarti keadaan tetap terjaga atau berlanjut, sinonimnya \"keberlanjutan\".', 2),
(914, 3, 'Kata \"kelestarian\" pada paragraf tersebut berkaitan dengan upaya...', 'merusak hutan', 'menjaga hutan agar tetap lestari', 'menebang pohon', 'membakar hutan', NULL, 'B', 'Kelestarian berkaitan dengan upaya menjaga sesuatu agar tetap terjaga, dalam hal ini hutan.', 3),
(915, 3, 'Antonim kata \"rusak\" adalah...', 'hancur', 'utuh', 'usang', 'lapuk', NULL, 'B', 'Antonim atau lawan kata dari \"rusak\" adalah \"utuh\".', 4),
(916, 4, 'Kata baku yang tepat adalah...', 'apotik', 'apotek', 'aptoek', 'apotheek', NULL, 'B', 'Bentuk baku sesuai KBBI adalah \"apotek\".', 0),
(917, 4, 'Sinonim kata \"pintar\" adalah...', 'bodoh', 'cerdas', 'malas', 'lambat', NULL, 'B', '\"Cerdas\" memiliki makna yang sama dengan \"pintar\".', 1),
(918, 4, 'Antonim kata \"besar\" adalah...', 'luas', 'kecil', 'tinggi', 'panjang', NULL, 'B', 'Lawan kata dari \"besar\" adalah \"kecil\".', 2),
(919, 4, 'Kata baku dari \"praktek\" adalah...', 'praktik', 'praktek', 'prsktik', 'praktikk', NULL, 'A', 'Bentuk baku sesuai KBBI adalah \"praktik\".', 3),
(920, 4, 'Kalimat yang menggunakan kata baku adalah...', 'Ia pergi ke apotik', 'Ia pergi ke apotek', 'Ia pergi ke apotheek', 'Ia pergi ke aphotek', NULL, 'B', '\"Apotek\" merupakan bentuk baku, sedangkan pilihan lain tidak sesuai KBBI.', 4),
(921, 5, 'Hewan yang berkembang biak dengan cara bertelur disebut...', 'ovipar', 'vivipar', 'ovovivipar', 'tunas', NULL, 'A', 'Hewan yang berkembang biak dengan bertelur disebut ovipar.', 0),
(922, 5, 'Proses tumbuhan hijau membuat makanan sendiri disebut...', 'respirasi', 'fotosintesis', 'transpirasi', 'fermentasi', NULL, 'B', 'Tumbuhan hijau membuat makanannya sendiri melalui proses fotosintesis.', 1),
(923, 5, 'Contoh hewan herbivora adalah...', 'singa', 'kambing', 'harimau', 'elang', NULL, 'B', 'Kambing adalah hewan pemakan tumbuhan (herbivora).', 2),
(924, 5, 'Bagian tumbuhan yang berfungsi menyerap air dan mineral dari tanah adalah...', 'daun', 'batang', 'akar', 'bunga', NULL, 'C', 'Akar berfungsi menyerap air dan mineral dari dalam tanah.', 3),
(925, 5, 'Hubungan antara kupu-kupu dan bunga yang saling menguntungkan disebut...', 'parasitisme', 'mutualisme', 'komensalisme', 'kompetisi', NULL, 'B', 'Kedua pihak sama-sama diuntungkan (kupu-kupu mendapat nektar, bunga terbantu penyerbukannya), disebut mutualisme.', 4),
(926, 6, 'Sumber energi yang dapat diperbarui adalah...', 'batu bara', 'minyak bumi', 'matahari', 'gas alam', NULL, 'C', 'Energi matahari termasuk sumber energi terbarukan karena tidak akan habis.', 0),
(927, 6, 'Perubahan energi pada setrika listrik adalah dari energi listrik menjadi energi...', 'gerak', 'panas', 'cahaya', 'bunyi', NULL, 'B', 'Setrika listrik mengubah energi listrik menjadi energi panas.', 1),
(928, 6, 'Alat yang mengubah energi listrik menjadi energi gerak adalah...', 'kipas angin', 'lampu', 'setrika', 'radio', NULL, 'A', 'Kipas angin mengubah energi listrik menjadi energi gerak (putaran kipas).', 2),
(929, 6, 'Energi yang dihasilkan oleh benda yang bergerak disebut energi...', 'potensial', 'kinetik', 'kimia', 'panas', NULL, 'B', 'Energi kinetik adalah energi yang dimiliki benda karena geraknya.', 3),
(930, 6, 'Proses perpindahan panas tanpa melalui zat perantara disebut...', 'konduksi', 'konveksi', 'radiasi', 'induksi', NULL, 'C', 'Radiasi adalah perpindahan panas tanpa memerlukan zat perantara, contohnya panas matahari.', 4),
(931, 7, 'Penyelesaian dari 2x + 5 = 17 adalah...', 'x = 5', 'x = 6', 'x = 7', 'x = 8', NULL, 'B', '2x = 17 - 5 = 12, sehingga x = 6.', 0),
(932, 7, 'Bentuk sederhana dari 3x + 2y - x + 5y adalah...', '2x + 7y', '4x + 7y', '2x + 3y', '3x + 7y', NULL, 'A', '3x - x = 2x dan 2y + 5y = 7y, sehingga hasilnya 2x + 7y.', 1),
(933, 7, 'Jika 3(x - 2) = 15, maka x = ...', '5', '6', '7', '8', NULL, 'C', '3x - 6 = 15, maka 3x = 21, sehingga x = 7.', 2),
(934, 7, 'Nilai x yang memenuhi (x/4) + 3 = 7 adalah...', '12', '14', '16', '18', NULL, 'C', 'x/4 = 7 - 3 = 4, sehingga x = 16.', 3),
(935, 7, 'Hasil dari 5x - 3x + 2 untuk x = 4 adalah...', '8', '10', '12', '14', NULL, 'B', '5x - 3x + 2 = 2x + 2 = 2(4) + 2 = 10.', 4),
(936, 8, 'Luas persegi panjang dengan panjang 12 cm dan lebar 7 cm adalah...', '19 cm²', '70 cm²', '84 cm²', '96 cm²', NULL, 'C', 'Luas = panjang x lebar = 12 x 7 = 84 cm².', 0),
(937, 8, 'Keliling lingkaran dengan jari-jari 7 cm (π = 22/7) adalah...', '22 cm', '44 cm', '66 cm', '88 cm', NULL, 'B', 'Keliling = 2 x π x r = 2 x 22/7 x 7 = 44 cm.', 1),
(938, 8, 'Volume kubus dengan panjang rusuk 5 cm adalah...', '25 cm³', '100 cm³', '125 cm³', '150 cm³', NULL, 'C', 'Volume kubus = rusuk³ = 5³ = 125 cm³.', 2),
(939, 8, 'Luas permukaan balok dengan p = 6 cm, l = 4 cm, t = 3 cm adalah...', '72 cm²', '84 cm²', '96 cm²', '108 cm²', NULL, 'D', 'Luas permukaan balok = 2(pl + pt + lt) = 2(24 + 18 + 12) = 2 x 54 = 108 cm².', 3),
(940, 8, 'Sebuah segitiga memiliki alas 10 cm dan tinggi 8 cm. Luasnya adalah...', '18 cm²', '40 cm²', '80 cm²', '90 cm²', NULL, 'B', 'Luas segitiga = (alas x tinggi) / 2 = (10 x 8) / 2 = 40 cm².', 4),
(941, 9, 'Tujuan utama teks eksposisi adalah...', 'menghibur pembaca', 'menyampaikan informasi/pendapat disertai fakta', 'menceritakan pengalaman pribadi', 'menggambarkan suasana secara detail', NULL, 'B', 'Teks eksposisi bertujuan menyampaikan informasi atau pendapat yang didukung oleh fakta.', 0),
(942, 9, 'Struktur teks eksposisi yang tepat adalah...', 'orientasi-komplikasi-resolusi', 'tesis-argumentasi-penegasan ulang', 'pembuka-isi-penutup surat', 'abstrak-orientasi-krisis', NULL, 'B', 'Teks eksposisi tersusun atas tesis, argumentasi, dan penegasan ulang.', 1),
(943, 9, 'Kalimat fakta ditunjukkan oleh...', 'Menurut saya, hari ini sangat panas', 'Indonesia terdiri dari lebih dari 17.000 pulau', 'Sepertinya akan turun hujan', 'Saya rasa makanan ini enak', NULL, 'B', 'Kalimat fakta berisi kebenaran yang dapat dibuktikan, bukan pendapat pribadi.', 2),
(944, 9, 'Konjungsi yang menyatakan sebab akibat adalah...', 'dan', 'tetapi', 'sehingga', 'atau', NULL, 'C', '\"Sehingga\" digunakan untuk menghubungkan sebab dengan akibatnya.', 3),
(945, 9, 'Kalimat yang berpola Subjek-Predikat-Objek adalah...', 'Adik bermain di taman', 'Ibu memasak nasi goreng', 'Kucing itu lucu sekali', 'Di sekolah, kami belajar', NULL, 'B', '\"Ibu (S) memasak (P) nasi goreng (O)\" adalah kalimat berpola S-P-O.', 4),
(946, 10, '\"Suaranya menggelegar bagai petir di siang bolong\" menggunakan majas...', 'metafora', 'personifikasi', 'hiperbola', 'ironi', NULL, 'C', 'Ungkapan yang melebih-lebihkan suatu keadaan termasuk majas hiperbola.', 0),
(947, 10, '\"Daun-daun menari ditiup angin\" menggunakan majas...', 'personifikasi', 'simile', 'hiperbola', 'litotes', NULL, 'A', 'Memberi sifat manusia (menari) pada benda mati (daun) adalah majas personifikasi.', 1),
(948, 10, 'Unsur intrinsik yang menunjukkan tempat dan waktu terjadinya cerita disebut...', 'tema', 'alur', 'latar', 'penokohan', NULL, 'C', 'Latar mencakup tempat, waktu, dan suasana terjadinya cerita.', 2),
(949, 10, 'Rangkaian peristiwa dalam sebuah cerita disebut...', 'tema', 'alur', 'sudut pandang', 'amanat', NULL, 'B', 'Alur adalah rangkaian peristiwa yang membentuk jalannya cerita.', 3),
(950, 10, 'Pesan moral yang ingin disampaikan pengarang melalui cerita disebut...', 'tema', 'alur', 'latar', 'amanat', NULL, 'D', 'Amanat adalah pesan moral yang ingin disampaikan pengarang kepada pembaca.', 4),
(951, 11, 'Organ yang berfungsi memompa darah ke seluruh tubuh adalah...', 'paru-paru', 'jantung', 'hati', 'ginjal', NULL, 'B', 'Jantung berfungsi memompa darah ke seluruh tubuh.', 0),
(952, 11, 'Proses pertukaran oksigen dan karbon dioksida terjadi di...', 'alveolus', 'trakea', 'bronkus', 'laring', NULL, 'A', 'Pertukaran gas oksigen dan karbon dioksida terjadi di alveolus paru-paru.', 1),
(953, 11, 'Enzim yang berfungsi mengubah amilum menjadi glukosa dihasilkan oleh...', 'lambung', 'usus besar', 'kelenjar ludah', 'hati', NULL, 'C', 'Kelenjar ludah menghasilkan enzim amilase/ptialin yang mengubah amilum menjadi glukosa.', 2),
(954, 11, 'Organ ekskresi yang menyaring darah dan menghasilkan urine adalah...', 'hati', 'ginjal', 'kulit', 'paru-paru', NULL, 'B', 'Ginjal berfungsi menyaring darah dan menghasilkan urine.', 3),
(955, 11, 'Bagian otak yang mengatur keseimbangan tubuh adalah...', 'otak besar', 'otak kecil', 'sumsum lanjutan', 'sumsum tulang belakang', NULL, 'B', 'Otak kecil (serebelum) berfungsi mengatur keseimbangan dan koordinasi gerak tubuh.', 4),
(956, 12, 'Perubahan wujud dari cair menjadi gas disebut...', 'membeku', 'menguap', 'mengembun', 'menyublim', NULL, 'B', 'Perubahan wujud cair menjadi gas disebut menguap.', 0),
(957, 12, 'Campuran homogen antara dua zat atau lebih disebut...', 'suspensi', 'koloid', 'larutan', 'emulsi', NULL, 'C', 'Campuran homogen yang partikelnya tidak dapat dibedakan disebut larutan.', 1),
(958, 12, 'Contoh perubahan kimia adalah...', 'es mencair', 'kayu dibakar menjadi arang', 'air menguap', 'gula larut dalam air', NULL, 'B', 'Pembakaran kayu menghasilkan zat baru (arang) sehingga termasuk perubahan kimia.', 2),
(959, 12, 'Zat yang memiliki pH kurang dari 7 bersifat...', 'asam', 'basa', 'netral', 'garam', NULL, 'A', 'Zat dengan pH kurang dari 7 bersifat asam.', 3),
(960, 12, 'Unsur yang memiliki lambang kimia \"O\" adalah...', 'Oksigen', 'Emas', 'Perak', 'Osmium', NULL, 'A', 'Lambang kimia \"O\" digunakan untuk unsur Oksigen.', 4),
(961, 13, 'She ___ to school every day.', 'go', 'goes', 'going', 'gone', NULL, 'B', 'Subjek tunggal (she) pada simple present menggunakan kata kerja + s/es: \"goes\".', 0),
(962, 13, 'They ___ football yesterday.', 'play', 'plays', 'played', 'playing', NULL, 'C', 'Kata keterangan \"yesterday\" menandakan simple past tense: \"played\".', 1),
(963, 13, 'Choose the correct simple past form of \"eat\".', 'eated', 'ate', 'eaten', 'eating', NULL, 'B', 'Bentuk lampau (past tense) dari \"eat\" adalah \"ate\".', 2),
(964, 13, 'My father ___ coffee every morning.', 'drink', 'drinks', 'drank', 'drinking', NULL, 'B', 'Subjek tunggal (my father) pada simple present menggunakan \"drinks\".', 3),
(965, 13, 'We ___ our homework last night.', 'finish', 'finishes', 'finished', 'finishing', NULL, 'C', '\"Last night\" menandakan simple past tense: \"finished\".', 4),
(966, 14, '\"My favorite animal is the elephant. Elephants are the largest land animals. They have big ears, a long trunk, and grey skin. Elephants use their trunks to drink water, eat food, and even take a bath. They live in groups called herds and are known for their intelligence and strong memory.\" What is the passage mainly about?', 'How elephants drink water', 'The description of elephants', 'The life of herds', 'The intelligence test of animals', NULL, 'B', 'Teks tersebut secara umum mendeskripsikan ciri-ciri dan kebiasaan gajah.', 0),
(967, 14, 'According to the text, elephants use their trunks for...', 'running', 'drinking, eating, and bathing', 'flying', 'sleeping', NULL, 'B', 'Teks menyebutkan gajah menggunakan belalainya untuk minum, makan, dan mandi.', 1),
(968, 14, 'The word \"herds\" in the text refers to...', 'a group of elephants', 'a single elephant', 'baby elephants', 'elephant food', NULL, 'A', '\"Herds\" berarti kelompok/kawanan, dalam konteks ini kelompok gajah.', 2),
(969, 14, 'Elephants are known for...', 'being lazy', 'being fast runners', 'intelligence and strong memory', 'being colorful', NULL, 'C', 'Teks menyebutkan gajah dikenal karena kecerdasan dan daya ingatnya yang kuat.', 3),
(970, 14, 'What color is an elephant\'s skin according to the text?', 'Brown', 'Grey', 'Black', 'White', NULL, 'B', 'Teks menyebutkan gajah memiliki kulit berwarna abu-abu (grey).', 4),
(971, 15, 'Akar-akar dari x² - 5x + 6 = 0 adalah...', '1 dan 6', '2 dan 3', '-2 dan -3', '1 dan 5', NULL, 'B', 'x² - 5x + 6 = (x - 2)(x - 3), sehingga akar-akarnya 2 dan 3.', 0),
(972, 15, 'Diskriminan dari persamaan x² + 4x + 4 = 0 adalah...', '0', '4', '8', '16', NULL, 'A', 'D = b² - 4ac = 16 - 4(1)(4) = 0.', 1),
(973, 15, 'Nilai minimum dari fungsi f(x) = x² - 4x + 3 adalah...', '-1', '0', '1', '3', NULL, 'A', 'Titik puncak di x = -b/2a = 2, f(2) = 4 - 8 + 3 = -1.', 2),
(974, 15, 'Jika f(x) = 2x + 3, maka f(5) = ...', '10', '11', '13', '15', NULL, 'C', 'f(5) = 2(5) + 3 = 13.', 3),
(975, 15, 'Titik potong grafik y = x² - 9 dengan sumbu x adalah...', '(3,0) dan (-3,0)', '(9,0) dan (-9,0)', '(0,3) dan (0,-3)', '(0,9) dan (0,-9)', NULL, 'A', 'x² - 9 = 0 -> x² = 9 -> x = ±3, sehingga titik potongnya (3,0) dan (-3,0).', 4),
(976, 16, 'Nilai dari sin 30° adalah...', '1/2', '√2/2', '√3/2', '1', NULL, 'A', 'sin 30° = 1/2, nilai sudut istimewa.', 0),
(977, 16, 'Nilai dari cos 60° adalah...', '1/2', '√2/2', '√3/2', '0', NULL, 'A', 'cos 60° = 1/2, nilai sudut istimewa.', 1),
(978, 16, 'Nilai dari tan 45° adalah...', '0', '1/2', '1', '√3', NULL, 'C', 'tan 45° = 1, nilai sudut istimewa.', 2),
(979, 16, 'Jika sin θ = 3/5 pada segitiga siku-siku, maka cos θ = ...', '3/5', '4/5', '5/3', '5/4', NULL, 'B', 'Menggunakan segitiga 3-4-5 (Pythagoras): sisi lainnya 4, sehingga cos θ = 4/5.', 3),
(980, 16, 'Nilai dari sin²30° + cos²30° adalah...', '0', '1/2', '1', '2', NULL, 'C', 'Berdasarkan identitas trigonometri dasar, sin²θ + cos²θ = 1 untuk semua θ.', 4),
(981, 17, 'Tujuan teks argumentasi adalah...', 'menceritakan kisah', 'meyakinkan pembaca dengan alasan dan bukti', 'menghibur pembaca', 'memberi petunjuk langkah', NULL, 'B', 'Teks argumentasi bertujuan meyakinkan pembaca melalui alasan logis dan bukti yang kuat.', 0),
(982, 17, 'Bagian karya ilmiah yang berisi rumusan masalah dan tujuan penelitian disebut...', 'pendahuluan', 'kajian pustaka', 'metodologi', 'kesimpulan', NULL, 'A', 'Rumusan masalah dan tujuan penelitian dituliskan pada bagian pendahuluan.', 1),
(983, 17, 'Kalimat opini ditunjukkan oleh...', 'Air mendidih pada suhu 100°C', 'Menurut saya, pendidikan daring kurang efektif', 'Indonesia beribu kota di Jakarta', 'Satu tahun terdiri dari 12 bulan', NULL, 'B', 'Kalimat yang mengandung pendapat pribadi (\"menurut saya\") termasuk kalimat opini.', 2),
(984, 17, 'Daftar pustaka disusun berdasarkan urutan...', 'tahun terbit', 'abjad nama pengarang', 'judul buku', 'jumlah halaman', NULL, 'B', 'Daftar pustaka disusun berdasarkan abjad nama belakang pengarang.', 3),
(985, 17, 'Paragraf yang berisi kesimpulan dan saran dalam karya ilmiah disebut...', 'pendahuluan', 'isi', 'penutup', 'abstrak', NULL, 'C', 'Kesimpulan dan saran dituliskan pada bagian penutup karya ilmiah.', 4),
(986, 18, 'Rima akhir yang sama pada setiap baris puisi disebut...', 'irama', 'rima', 'tipografi', 'diksi', NULL, 'B', 'Persamaan bunyi pada akhir baris puisi disebut rima.', 0),
(987, 18, 'Pemilihan kata yang tepat dan indah dalam puisi disebut...', 'diksi', 'rima', 'amanat', 'tema', NULL, 'A', 'Diksi adalah pemilihan kata yang cermat dan indah dalam sebuah puisi.', 1),
(988, 18, 'Majas yang membandingkan dua hal secara langsung menggunakan kata \"bagai\" atau \"seperti\" disebut...', 'metafora', 'simile', 'personifikasi', 'hiperbola', NULL, 'B', 'Perbandingan eksplisit menggunakan kata pembanding disebut majas simile.', 2),
(989, 18, 'Bentuk visual atau tata wajah puisi disebut...', 'tipografi', 'rima', 'citraan', 'diksi', NULL, 'A', 'Tipografi adalah bentuk visual atau tata letak penulisan puisi.', 3),
(990, 18, 'Pesan yang ingin disampaikan penyair melalui puisinya disebut...', 'tema', 'amanat', 'citraan', 'rima', NULL, 'B', 'Amanat adalah pesan yang ingin disampaikan penyair kepada pembaca.', 4),
(991, 19, '\"Last summer, my family and I went to Bali for a vacation. We visited many beautiful beaches and tasted delicious local food. On the third day, we went snorkeling and saw colorful fish. It was an unforgettable experience, and we hope to go back again someday.\" What type of text is this?', 'Narrative text', 'Recount text', 'Descriptive text', 'Procedure text', NULL, 'B', 'Teks menceritakan pengalaman pribadi secara kronologis, ciri khas recount text.', 0),
(992, 19, 'Where did the family go for vacation?', 'Lombok', 'Bali', 'Jakarta', 'Yogyakarta', NULL, 'B', 'Teks menyebutkan keluarga tersebut pergi berlibur ke Bali.', 1),
(993, 19, 'What did they do on the third day?', 'Went shopping', 'Went snorkeling', 'Went hiking', 'Went fishing', NULL, 'B', 'Pada hari ketiga, mereka pergi snorkeling dan melihat ikan berwarna-warni.', 2),
(994, 19, 'The word \"unforgettable\" in the text means...', 'easy to forget', 'impossible to remember', 'memorable', 'boring', NULL, 'C', '\"Unforgettable\" berarti sesuatu yang berkesan dan sulit dilupakan, sinonimnya \"memorable\".', 3),
(995, 19, 'What is the writer\'s hope at the end of the text?', 'To never go back', 'To visit a new place', 'To go back to Bali again', 'To move to Bali', NULL, 'C', 'Teks menyebutkan mereka berharap dapat kembali ke Bali suatu saat nanti.', 4),
(996, 20, 'If it rains tomorrow, I ___ at home.', 'stay', 'will stay', 'stayed', 'staying', NULL, 'B', 'Conditional type 1 (kemungkinan nyata di masa depan) menggunakan \"will + verb\".', 0),
(997, 20, 'If I ___ rich, I would travel the world.', 'am', 'was', 'were', 'be', NULL, 'C', 'Conditional type 2 (pengandaian tidak nyata) menggunakan \"were\" untuk semua subjek.', 1),
(998, 20, 'By next year, she ___ from university.', 'will graduate', 'will have graduated', 'graduates', 'graduated', NULL, 'B', '\"By next year\" menandakan future perfect tense: \"will have graduated\".', 2),
(999, 20, 'She has ___ her homework already.', 'finish', 'finished', 'finishing', 'finishes', NULL, 'B', 'Present perfect tense menggunakan \"has/have + past participle\": \"finished\".', 3),
(1000, 20, 'While I ___ dinner, the phone rang.', 'cook', 'cooked', 'was cooking', 'have cooked', NULL, 'C', 'Past continuous digunakan untuk kejadian yang sedang berlangsung ketika kejadian lain (past simple) terjadi.', 4),
(1001, 21, 'Benda bermassa 2 kg dikenai gaya resultan 10 N. Percepatannya adalah...', '2 m/s²', '5 m/s²', '10 m/s²', '20 m/s²', NULL, 'B', 'Berdasarkan Hukum II Newton, a = F/m = 10/2 = 5 m/s².', 0),
(1002, 21, 'Sebuah mobil bergerak dengan kecepatan tetap 20 m/s selama 5 sekon. Jarak yang ditempuh adalah...', '25 m', '50 m', '100 m', '200 m', NULL, 'C', 'Jarak = kecepatan x waktu = 20 x 5 = 100 m.', 1),
(1003, 21, 'Hukum I Newton disebut juga hukum...', 'aksi-reaksi', 'kelembaman', 'gravitasi', 'percepatan', NULL, 'B', 'Hukum I Newton menyatakan sifat kelembaman (inersia) suatu benda.', 2),
(1004, 21, 'Benda jatuh bebas dari ketinggian tanpa kecepatan awal termasuk gerak...', 'GLB', 'GLBB dipercepat', 'GLBB diperlambat', 'gerak melingkar', NULL, 'B', 'Benda jatuh bebas mengalami percepatan gravitasi sehingga kecepatannya terus bertambah (GLBB dipercepat).', 3),
(1005, 21, 'Pasangan gaya aksi-reaksi terjadi sesuai hukum Newton ke...', 'I', 'II', 'III', 'IV', NULL, 'C', 'Hukum III Newton menjelaskan pasangan gaya aksi-reaksi.', 4),
(1006, 22, 'Usaha yang dilakukan oleh gaya 20 N yang memindahkan benda sejauh 5 m searah gaya adalah...', '25 J', '50 J', '100 J', '150 J', NULL, 'C', 'W = F x s = 20 x 5 = 100 Joule.', 0),
(1007, 22, 'Energi kinetik benda bermassa 4 kg yang bergerak dengan kecepatan 5 m/s adalah...', '20 J', '50 J', '100 J', '200 J', NULL, 'B', 'Ek = 1/2 x m x v² = 1/2 x 4 x 25 = 50 Joule.', 1),
(1008, 22, 'Momentum benda bermassa 3 kg yang bergerak dengan kecepatan 4 m/s adalah...', '7 kg.m/s', '12 kg.m/s', '24 kg.m/s', '48 kg.m/s', NULL, 'B', 'p = m x v = 3 x 4 = 12 kg.m/s.', 2),
(1009, 22, 'Satuan energi dalam SI adalah...', 'Newton', 'Watt', 'Joule', 'Pascal', NULL, 'C', 'Satuan energi dalam Sistem Internasional adalah Joule.', 3),
(1010, 22, 'Hukum kekekalan energi menyatakan bahwa energi...', 'dapat diciptakan', 'dapat dimusnahkan', 'tidak dapat diciptakan atau dimusnahkan, hanya berubah bentuk', 'selalu bertambah', NULL, 'C', 'Hukum kekekalan energi menyatakan energi total selalu tetap, hanya dapat berubah bentuk.', 4),
(1011, 23, 'Partikel penyusun atom yang bermuatan positif adalah...', 'elektron', 'proton', 'neutron', 'positron', NULL, 'B', 'Proton adalah partikel penyusun atom yang bermuatan positif.', 0),
(1012, 23, 'Nomor atom menunjukkan jumlah...', 'neutron', 'proton', 'elektron dan neutron', 'massa atom', NULL, 'B', 'Nomor atom sama dengan jumlah proton dalam inti atom.', 1),
(1013, 23, 'Unsur-unsur dalam satu golongan pada tabel periodik memiliki kesamaan dalam...', 'jumlah neutron', 'jumlah elektron valensi', 'nomor massa', 'jumlah kulit atom', NULL, 'B', 'Unsur dalam satu golongan memiliki jumlah elektron valensi yang sama.', 2),
(1014, 23, 'Konfigurasi elektron dari atom dengan nomor atom 11 (Natrium) adalah...', '2,8,1', '2,8,2', '2,7,2', '2,8,8', NULL, 'A', 'Natrium (Na) dengan nomor atom 11 memiliki konfigurasi elektron 2, 8, 1.', 3),
(1015, 23, 'Unsur golongan VIIIA disebut juga golongan...', 'alkali', 'alkali tanah', 'halogen', 'gas mulia', NULL, 'D', 'Golongan VIIIA pada tabel periodik disebut golongan gas mulia.', 4),
(1016, 24, 'Dalam reaksi kimia, jumlah massa zat sebelum dan sesudah reaksi adalah...', 'bertambah', 'berkurang', 'tetap', 'tidak menentu', NULL, 'C', 'Sesuai hukum kekekalan massa Lavoisier, massa zat sebelum dan sesudah reaksi selalu tetap.', 0),
(1017, 24, 'Koefisien reaksi yang setara untuk reaksi H2 + O2 -> H2O adalah...', 'H2 + O2 -> H2O', '2H2 + O2 -> 2H2O', 'H2 + 2O2 -> H2O', '2H2 + 2O2 -> 2H2O', NULL, 'B', 'Persamaan setara: 2H2 + O2 -> 2H2O, agar jumlah atom H dan O sama di kedua ruas.', 1),
(1018, 24, 'Mol adalah satuan yang menyatakan jumlah...', 'massa zat', 'partikel zat', 'volume zat', 'suhu zat', NULL, 'B', 'Mol adalah satuan jumlah partikel (atom, molekul, atau ion) suatu zat.', 2),
(1019, 24, '1 mol suatu zat mengandung partikel sebanyak bilangan Avogadro, yaitu...', '6,02 x 10^23', '3,14 x 10^23', '6,02 x 10^20', '1,6 x 10^23', NULL, 'A', 'Bilangan Avogadro adalah 6,02 x 10^23 partikel per mol.', 3),
(1020, 24, 'Reaksi antara asam dan basa menghasilkan...', 'gas dan air', 'garam dan air', 'endapan dan gas', 'logam dan air', NULL, 'B', 'Reaksi asam dengan basa (reaksi netralisasi) menghasilkan garam dan air.', 4),
(1021, 25, 'Organel sel yang berfungsi sebagai penghasil energi adalah...', 'nukleus', 'mitokondria', 'ribosom', 'lisosom', NULL, 'B', 'Mitokondria berfungsi sebagai tempat respirasi sel penghasil energi (ATP).', 0),
(1022, 25, 'Bagian sel yang mengatur keluar masuknya zat disebut...', 'dinding sel', 'membran sel', 'sitoplasma', 'nukleus', NULL, 'B', 'Membran sel bersifat selektif permeabel dan mengatur keluar masuknya zat.', 1),
(1023, 25, 'Jaringan pada tumbuhan yang berfungsi mengangkut air dan mineral dari akar ke daun adalah...', 'floem', 'xilem', 'epidermis', 'parenkim', NULL, 'B', 'Xilem mengangkut air dan mineral dari akar menuju daun.', 2),
(1024, 25, 'Organel yang hanya dimiliki oleh sel tumbuhan adalah...', 'mitokondria', 'ribosom', 'kloroplas', 'nukleus', NULL, 'C', 'Kloroplas adalah organel fotosintesis yang hanya dimiliki sel tumbuhan.', 3),
(1025, 25, 'Proses pembelahan sel untuk pertumbuhan dan perbaikan jaringan disebut...', 'meiosis', 'mitosis', 'fertilisasi', 'fragmentasi', NULL, 'B', 'Mitosis adalah pembelahan sel untuk pertumbuhan dan perbaikan jaringan tubuh.', 4),
(1026, 26, 'Organisme yang mampu membuat makanan sendiri disebut...', 'konsumen', 'produsen', 'dekomposer', 'predator', NULL, 'B', 'Produsen adalah organisme yang mampu membuat makanannya sendiri melalui fotosintesis.', 0),
(1027, 26, 'Hubungan antara benalu dan pohon inangnya disebut...', 'mutualisme', 'komensalisme', 'parasitisme', 'netralisme', NULL, 'C', 'Benalu merugikan pohon inangnya sehingga hubungannya disebut parasitisme.', 1),
(1028, 26, 'Urutan makan dan dimakan dalam suatu ekosistem disebut...', 'rantai makanan', 'jaring laba-laba', 'piramida energi', 'simbiosis', NULL, 'A', 'Rantai makanan adalah urutan proses makan dan dimakan antarorganisme.', 2),
(1029, 26, 'Organisme yang menguraikan sisa makhluk hidup disebut...', 'produsen', 'konsumen', 'dekomposer', 'predator', NULL, 'C', 'Dekomposer (pengurai) menguraikan sisa-sisa makhluk hidup menjadi zat sederhana.', 3),
(1030, 26, 'Semua populasi makhluk hidup yang berinteraksi di suatu daerah disebut...', 'populasi', 'komunitas', 'individu', 'bioma', NULL, 'B', 'Komunitas adalah kumpulan berbagai populasi yang saling berinteraksi di suatu daerah.', 4),
(1031, 27, 'Semua siswa yang rajin belajar lulus ujian. Sebagian siswa kelas XII rajin belajar. Simpulan yang tepat adalah...', 'Semua siswa kelas XII lulus ujian', 'Sebagian siswa kelas XII lulus ujian', 'Semua siswa kelas XII rajin belajar', 'Tidak ada siswa kelas XII yang lulus ujian', 'Semua siswa yang lulus ujian rajin belajar', 'B', 'Karena sebagian siswa XII rajin belajar, dan semua yang rajin belajar lulus, maka simpulan valid hanya \"sebagian siswa XII lulus ujian\".', 0),
(1032, 27, 'Perhatikan deret berikut: 2, 6, 12, 20, 30, ... Angka selanjutnya adalah...', '36', '40', '42', '44', '48', 'C', 'Selisih antar suku bertambah 2 setiap kali (4, 6, 8, 10, 12), sehingga suku berikutnya 30 + 12 = 42.', 1),
(1033, 27, 'DOKTER : PASIEN = GURU : ...', 'Sekolah', 'Buku', 'Murid', 'Kelas', 'Papan tulis', 'C', 'Dokter merawat pasien, sebagaimana guru mengajar murid — hubungan pemberi dan penerima layanan.', 2),
(1034, 27, 'Jika hari hujan, maka jalan basah. Jalan tidak basah. Simpulan yang tepat adalah...', 'Hari hujan', 'Hari tidak hujan', 'Jalan basah', 'Tidak dapat disimpulkan', 'Hari akan hujan', 'B', 'Menggunakan modus tollens: karena akibat (jalan basah) tidak terjadi, maka sebabnya (hari hujan) juga tidak terjadi.', 3),
(1035, 27, 'Perhatikan deret huruf berikut: A, C, F, J, O, ... Huruf selanjutnya adalah...', 'S', 'T', 'U', 'V', 'W', 'C', 'Selisih posisi huruf bertambah 1 setiap kali (+2, +3, +4, +5, +6): O (posisi 15) + 6 = posisi 21 = U.', 4),
(1036, 28, '\"Penggunaan plastik sekali pakai telah menjadi masalah lingkungan yang serius di berbagai negara, termasuk Indonesia. Sampah plastik yang sulit terurai mencemari lautan dan mengancam kehidupan biota laut. Beberapa daerah telah menerapkan kebijakan pelarangan kantong plastik di pusat perbelanjaan sebagai upaya mengurangi dampak buruk tersebut. Meskipun demikian, kesadaran masyarakat untuk mengurangi penggunaan plastik masih perlu terus ditingkatkan.\" Gagasan utama paragraf tersebut adalah...', 'Kebijakan pelarangan kantong plastik', 'Masalah sampah plastik sekali pakai dan upaya mengatasinya', 'Biota laut yang terancam punah', 'Kesadaran masyarakat Indonesia', 'Pusat perbelanjaan di Indonesia', 'B', 'Seluruh kalimat mendukung gagasan utama tentang masalah sampah plastik dan upaya mengatasinya.', 0),
(1037, 28, 'Kata \"biota\" pada teks tersebut memiliki makna...', 'tumbuhan darat', 'makhluk hidup di suatu lingkungan', 'bahan kimia', 'jenis plastik', 'limbah industri', 'B', '\"Biota\" merujuk pada keseluruhan makhluk hidup (flora dan fauna) di suatu lingkungan, dalam konteks ini lautan.', 1),
(1038, 28, 'Berdasarkan teks, upaya yang telah dilakukan untuk mengurangi dampak sampah plastik adalah...', 'Mendaur ulang seluruh plastik', 'Melarang produksi plastik', 'Melarang kantong plastik di pusat perbelanjaan', 'Membakar sampah plastik', 'Mengekspor sampah plastik', 'C', 'Teks menyebutkan beberapa daerah telah menerapkan kebijakan pelarangan kantong plastik di pusat perbelanjaan.', 2),
(1039, 28, 'Simpulan yang tepat berdasarkan paragraf tersebut adalah...', 'Masalah plastik sudah sepenuhnya teratasi', 'Kesadaran masyarakat perlu terus ditingkatkan meski ada kebijakan', 'Semua negara sudah melarang plastik', 'Biota laut tidak terpengaruh sampah plastik', 'Plastik sekali pakai tidak berbahaya', 'B', 'Kalimat terakhir paragraf menegaskan bahwa kesadaran masyarakat masih perlu terus ditingkatkan.', 3),
(1040, 28, 'Hubungan antar kalimat pada paragraf tersebut bersifat...', 'perbandingan', 'sebab-akibat dan penegasan', 'pertentangan tanpa hubungan', 'kronologis peristiwa', 'tidak berhubungan', 'B', 'Paragraf menjelaskan masalah (sebab), upaya yang dilakukan (akibat/respons), lalu penegasan bahwa kesadaran perlu ditingkatkan.', 4),
(1041, 29, '\"Renewable energy sources, such as solar and wind power, are becoming increasingly important as the world seeks to reduce its dependence on fossil fuels. Unlike coal or oil, these sources do not produce harmful emissions when generating electricity. However, the transition to renewable energy still faces challenges, including high initial costs and the need for reliable energy storage systems.\" What is the main topic of the passage?', 'The history of fossil fuels', 'The growing importance and challenges of renewable energy', 'How solar panels are made', 'The cost of oil production', 'Energy storage systems only', 'B', 'Teks membahas pentingnya energi terbarukan yang semakin meningkat serta tantangan yang masih dihadapi.', 0),
(1042, 29, 'According to the passage, what advantage do renewable sources have over fossil fuels?', 'They are cheaper to install', 'They do not produce harmful emissions', 'They require no storage', 'They are used more widely today', 'They generate more electricity', 'B', 'Teks menyebutkan sumber energi terbarukan tidak menghasilkan emisi berbahaya saat menghasilkan listrik.', 1),
(1043, 29, 'The word \"transition\" in the passage most nearly means...', 'destruction', 'change/shift', 'investment', 'reduction', 'production', 'B', '\"Transition\" berarti proses perubahan atau peralihan dari satu keadaan ke keadaan lain.', 2),
(1044, 29, 'What challenge is mentioned regarding renewable energy?', 'Lack of public interest', 'High initial costs and storage issues', 'Government bans', 'Too much electricity generated', 'Shortage of workers', 'B', 'Teks menyebutkan tantangan berupa biaya awal yang tinggi dan kebutuhan sistem penyimpanan energi.', 3),
(1045, 29, 'What can be inferred from the passage?', 'Fossil fuels will be banned immediately', 'Renewable energy adoption is growing but not without obstacles', 'Solar power produces harmful emissions', 'Wind power is no longer used', 'Energy storage is not important', 'B', 'Simpulan yang tepat adalah adopsi energi terbarukan terus berkembang meski masih menghadapi berbagai tantangan.', 4),
(1046, 30, 'Sebuah toko memberikan diskon 20% untuk barang seharga Rp150.000. Harga setelah diskon adalah...', 'Rp100.000', 'Rp110.000', 'Rp120.000', 'Rp130.000', 'Rp140.000', 'C', 'Diskon = 20% x 150.000 = 30.000, sehingga harga setelah diskon = 150.000 - 30.000 = 120.000.', 0),
(1047, 30, 'Jika kecepatan rata-rata sebuah mobil 60 km/jam, waktu yang dibutuhkan untuk menempuh jarak 150 km adalah...', '2 jam', '2,5 jam', '3 jam', '3,5 jam', '4 jam', 'B', 'Waktu = jarak / kecepatan = 150 / 60 = 2,5 jam.', 1),
(1048, 30, 'Perbandingan uang Andi dan Budi adalah 3:5. Jika jumlah uang mereka Rp160.000, uang Budi adalah...', 'Rp60.000', 'Rp80.000', 'Rp100.000', 'Rp120.000', 'Rp140.000', 'C', 'Total bagian = 3 + 5 = 8, uang Budi = 5/8 x 160.000 = 100.000.', 2),
(1049, 30, 'Sebuah data nilai ujian: 70, 80, 90, 60, 100. Rata-rata nilai tersebut adalah...', '70', '75', '80', '85', '90', 'C', 'Jumlah nilai = 400, rata-rata = 400 / 5 = 80.', 3),
(1050, 30, 'Jika 2 pekerja menyelesaikan suatu pekerjaan dalam 12 hari, maka 4 pekerja (dengan laju kerja sama) akan menyelesaikan pekerjaan yang sama dalam...', '3 hari', '6 hari', '8 hari', '12 hari', '24 hari', 'B', 'Total hari-kerja tetap = 2 x 12 = 24 hari-kerja, sehingga dengan 4 pekerja = 24 / 4 = 6 hari.', 4);

-- --------------------------------------------------------

--
-- Table structure for table `quiz_answers`
--

CREATE TABLE `quiz_answers` (
  `id` int NOT NULL,
  `attempt_id` int NOT NULL,
  `question_id` int NOT NULL,
  `selected_option` enum('A','B','C','D','E') COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `is_correct` tinyint(1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `quiz_answers`
--

INSERT INTO `quiz_answers` (`id`, `attempt_id`, `question_id`, `selected_option`, `is_correct`) VALUES
(26, 6, 901, 'B', 1),
(27, 6, 902, 'C', 1),
(28, 6, 903, NULL, 0),
(29, 6, 904, NULL, 0),
(30, 6, 905, NULL, 0),
(31, 7, 961, 'B', 1),
(32, 7, 962, 'C', 1),
(33, 7, 963, 'B', 1),
(34, 7, 964, NULL, 0),
(35, 7, 965, NULL, 0),
(36, 8, 931, 'B', 1),
(37, 8, 932, 'A', 1),
(38, 8, 933, 'C', 1),
(39, 8, 934, NULL, 0),
(40, 8, 935, NULL, 0),
(41, 9, 951, 'B', 1),
(42, 9, 952, 'A', 1),
(43, 9, 953, 'C', 1),
(44, 9, 954, 'B', 1),
(45, 9, 955, NULL, 0),
(46, 10, 971, 'B', 1),
(47, 10, 972, 'A', 1),
(48, 10, 973, 'A', 1),
(49, 10, 974, NULL, 0),
(50, 10, 975, NULL, 0),
(51, 11, 976, 'A', 1),
(52, 11, 977, 'A', 1),
(53, 11, 978, 'C', 1),
(54, 11, 979, 'B', 1),
(55, 11, 980, NULL, 0),
(56, 12, 1031, 'B', 1),
(57, 12, 1032, 'C', 1),
(58, 12, 1033, 'C', 1),
(59, 12, 1034, NULL, 0),
(60, 12, 1035, NULL, 0),
(61, 13, 1036, 'B', 1),
(62, 13, 1037, 'B', 1),
(63, 13, 1038, 'C', 1),
(64, 13, 1039, 'B', 1),
(65, 13, 1040, NULL, 0),
(66, 14, 1046, 'C', 1),
(67, 14, 1047, 'B', 1),
(68, 14, 1048, 'C', 1),
(69, 14, 1049, 'C', 1),
(70, 14, 1050, NULL, 0),
(71, 15, 966, 'B', 1),
(72, 15, 967, 'B', 1),
(73, 15, 968, 'A', 1),
(74, 15, 969, 'C', 1),
(75, 15, 970, 'B', 1);

-- --------------------------------------------------------

--
-- Table structure for table `quiz_attempts`
--

CREATE TABLE `quiz_attempts` (
  `id` int NOT NULL,
  `user_id` int NOT NULL,
  `course_id` int NOT NULL,
  `score` float NOT NULL,
  `correct_count` int NOT NULL,
  `total_questions` int NOT NULL,
  `submitted_at` datetime NOT NULL DEFAULT (now())
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `quiz_attempts`
--

INSERT INTO `quiz_attempts` (`id`, `user_id`, `course_id`, `score`, `correct_count`, `total_questions`, `submitted_at`) VALUES
(6, 1, 1, 40, 2, 5, '2026-07-05 23:01:46'),
(7, 1, 13, 60, 3, 5, '2026-07-07 07:01:46'),
(8, 1, 7, 60, 3, 5, '2026-07-09 01:01:46'),
(9, 1, 11, 80, 4, 5, '2026-07-10 10:01:46'),
(10, 1, 15, 60, 3, 5, '2026-07-12 05:01:46'),
(11, 1, 16, 80, 4, 5, '2026-07-13 01:01:46'),
(12, 1, 27, 60, 3, 5, '2026-07-15 04:01:46'),
(13, 1, 28, 80, 4, 5, '2026-07-16 08:01:46'),
(14, 1, 30, 80, 4, 5, '2026-07-18 04:01:46'),
(15, 1, 14, 100, 5, 5, '2026-07-19 09:01:46');

-- --------------------------------------------------------

--
-- Table structure for table `reviews`
--

CREATE TABLE `reviews` (
  `id` int NOT NULL,
  `course_id` int NOT NULL,
  `user_id` int DEFAULT NULL,
  `author_name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `rating` int NOT NULL,
  `comment` text COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` datetime NOT NULL DEFAULT (now())
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `reviews`
--

INSERT INTO `reviews` (`id`, `course_id`, `user_id`, `author_name`, `rating`, `comment`, `created_at`) VALUES
(6, 1, NULL, 'Rani Puspita', 5, 'Penjelasannya gampang dipahami, soal-soalnya juga mirip sama yang keluar di UAS kemarin.', '2026-07-19 13:57:50'),
(7, 1, NULL, 'Fajar Nugroho', 4, 'Bagus buat latihan anak SD, pembahasannya jelas.', '2026-07-19 13:57:50'),
(8, 8, NULL, 'Siti Aminah', 5, 'Akhirnya paham konsep Pythagoras dan bangun ruang, langkah-langkah pengerjaannya runtut banget.', '2026-07-19 13:57:50'),
(9, 15, NULL, 'Bayu Saputra', 4, 'Materinya lengkap, tapi semoga ke depannya ditambah lebih banyak soal HOTS.', '2026-07-19 13:57:50'),
(10, 27, NULL, 'Dewi Lestari', 5, 'Sangat membantu persiapan UTBK, pembahasan logikanya detail dan mudah diikuti.', '2026-07-19 13:57:50'),
(11, 30, NULL, 'Arif Rahman', 4, 'Soal-soalnya menantang, cocok buat latihan sebelum tes beneran.', '2026-07-19 13:57:50');

-- --------------------------------------------------------

--
-- Table structure for table `subjects`
--

CREATE TABLE `subjects` (
  `id` int NOT NULL,
  `level_id` int NOT NULL,
  `code` varchar(20) COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(500) COLLATE utf8mb4_unicode_ci NOT NULL,
  `order` int NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `subjects`
--

INSERT INTO `subjects` (`id`, `level_id`, `code`, `name`, `description`, `order`) VALUES
(1, 1, 'MTK', 'Matematika', 'Latihan berhitung dan konsep dasar matematika SD.', 1),
(2, 1, 'BIN', 'Bahasa Indonesia', 'Latihan membaca, kosakata, dan tata bahasa Indonesia tingkat SD.', 2),
(3, 1, 'IPA', 'IPA', 'Latihan soal ilmu pengetahuan alam dasar untuk siswa SD.', 3),
(4, 2, 'MTK', 'Matematika', 'Latihan aljabar dan geometri dasar tingkat SMP.', 1),
(5, 2, 'BIN', 'Bahasa Indonesia', 'Latihan teks eksposisi, majas, dan unsur intrinsik cerita tingkat SMP.', 2),
(6, 2, 'IPA', 'IPA', 'Latihan sistem organ manusia dan kimia dasar tingkat SMP.', 3),
(7, 2, 'BIG', 'Bahasa Inggris', 'Latihan tata bahasa dan pemahaman bacaan bahasa Inggris tingkat SMP.', 4),
(8, 3, 'MTK', 'Matematika', 'Latihan fungsi kuadrat dan trigonometri tingkat SMA.', 1),
(9, 3, 'BIN', 'Bahasa Indonesia', 'Latihan teks argumentasi, karya ilmiah, dan puisi tingkat SMA.', 2),
(10, 3, 'BIG', 'Bahasa Inggris', 'Latihan reading dan grammar tingkat SMA.', 3),
(11, 3, 'FIS', 'Fisika', 'Latihan mekanika dan usaha-energi tingkat SMA.', 4),
(12, 3, 'KIM', 'Kimia', 'Latihan struktur atom dan reaksi kimia dasar tingkat SMA.', 5),
(13, 3, 'BIO', 'Biologi', 'Latihan sel, jaringan, dan ekosistem tingkat SMA.', 6),
(14, 4, 'PU', 'Penalaran Umum', 'Latihan penalaran logis, analitis, dan kuantitatif.', 1),
(15, 4, 'LBI', 'Literasi Bahasa Indonesia', 'Latihan pemahaman bacaan dan literasi Bahasa Indonesia gaya UTBK.', 2),
(16, 4, 'LBE', 'Literasi Bahasa Inggris', 'Latihan pemahaman bacaan Bahasa Inggris gaya UTBK.', 3),
(17, 4, 'PM', 'Penalaran Matematika', 'Latihan penalaran kuantitatif dan matematika terapan gaya UTBK.', 4);

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int NOT NULL,
  `email` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `hashed_password` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `full_name` varchar(255) COLLATE utf8mb4_unicode_ci NOT NULL,
  `created_at` datetime NOT NULL DEFAULT (now()),
  `is_admin` tinyint(1) NOT NULL DEFAULT '0',
  `is_plus` tinyint(1) NOT NULL DEFAULT '0',
  `google_id` varchar(255) COLLATE utf8mb4_unicode_ci DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `email`, `hashed_password`, `full_name`, `created_at`, `is_admin`, `is_plus`, `google_id`) VALUES
(1, 'daffa@gmail.com', '$2b$12$/ZpaVLJouEAIFdz66fANb.tQIINUv3gusiLCAKYzPBqq1QQsoqGf6', 'Daffa', '2026-07-19 07:31:27', 0, 0, NULL),
(3, 'admin@gmail.com', '$2b$12$rrhSMzkwuKk/PLGC84IUFeRdIvgyYnw3ptCT4JZ59JoV9A01F1urC', 'Admin Course', '2026-07-19 13:57:09', 1, 0, NULL),
(4, 'venlisiaputri21@gmail.com', '$2b$12$VpZ7QF22JjPujtblXa3QVug7M05XATgldJnYS9RWbsKOYhhYatZTC', 'Zera Valon', '2026-07-25 01:04:13', 0, 0, '112121105833881029953');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `books`
--
ALTER TABLE `books`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `code` (`code`),
  ADD KEY `grade_id` (`grade_id`);

--
-- Indexes for table `book_installs`
--
ALTER TABLE `book_installs`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `uq_book_install_user_book` (`user_id`,`book_id`),
  ADD KEY `book_id` (`book_id`);

--
-- Indexes for table `content_items`
--
ALTER TABLE `content_items`
  ADD PRIMARY KEY (`id`),
  ADD KEY `created_by_id` (`created_by_id`);

--
-- Indexes for table `courses`
--
ALTER TABLE `courses`
  ADD PRIMARY KEY (`id`),
  ADD KEY `subject_id` (`subject_id`);

--
-- Indexes for table `education_levels`
--
ALTER TABLE `education_levels`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `code` (`code`);

--
-- Indexes for table `math_grades`
--
ALTER TABLE `math_grades`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `code` (`code`);

--
-- Indexes for table `math_problems`
--
ALTER TABLE `math_problems`
  ADD PRIMARY KEY (`id`),
  ADD KEY `topic_id` (`topic_id`);

--
-- Indexes for table `math_topics`
--
ALTER TABLE `math_topics`
  ADD PRIMARY KEY (`id`),
  ADD KEY `grade_id` (`grade_id`);

--
-- Indexes for table `questions`
--
ALTER TABLE `questions`
  ADD PRIMARY KEY (`id`),
  ADD KEY `course_id` (`course_id`);

--
-- Indexes for table `quiz_answers`
--
ALTER TABLE `quiz_answers`
  ADD PRIMARY KEY (`id`),
  ADD KEY `attempt_id` (`attempt_id`),
  ADD KEY `question_id` (`question_id`);

--
-- Indexes for table `quiz_attempts`
--
ALTER TABLE `quiz_attempts`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `course_id` (`course_id`);

--
-- Indexes for table `reviews`
--
ALTER TABLE `reviews`
  ADD PRIMARY KEY (`id`),
  ADD KEY `course_id` (`course_id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `subjects`
--
ALTER TABLE `subjects`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `uq_subject_level_code` (`level_id`,`code`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `ix_users_email` (`email`),
  ADD UNIQUE KEY `google_id` (`google_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `books`
--
ALTER TABLE `books`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- AUTO_INCREMENT for table `book_installs`
--
ALTER TABLE `book_installs`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `content_items`
--
ALTER TABLE `content_items`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `courses`
--
ALTER TABLE `courses`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=31;

--
-- AUTO_INCREMENT for table `education_levels`
--
ALTER TABLE `education_levels`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `math_grades`
--
ALTER TABLE `math_grades`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `math_problems`
--
ALTER TABLE `math_problems`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=271;

--
-- AUTO_INCREMENT for table `math_topics`
--
ALTER TABLE `math_topics`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- AUTO_INCREMENT for table `questions`
--
ALTER TABLE `questions`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=1051;

--
-- AUTO_INCREMENT for table `quiz_answers`
--
ALTER TABLE `quiz_answers`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=91;

--
-- AUTO_INCREMENT for table `quiz_attempts`
--
ALTER TABLE `quiz_attempts`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- AUTO_INCREMENT for table `reviews`
--
ALTER TABLE `reviews`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `subjects`
--
ALTER TABLE `subjects`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `books`
--
ALTER TABLE `books`
  ADD CONSTRAINT `books_ibfk_1` FOREIGN KEY (`grade_id`) REFERENCES `math_grades` (`id`);

--
-- Constraints for table `book_installs`
--
ALTER TABLE `book_installs`
  ADD CONSTRAINT `book_installs_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `book_installs_ibfk_2` FOREIGN KEY (`book_id`) REFERENCES `books` (`id`);

--
-- Constraints for table `content_items`
--
ALTER TABLE `content_items`
  ADD CONSTRAINT `content_items_ibfk_1` FOREIGN KEY (`created_by_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `courses`
--
ALTER TABLE `courses`
  ADD CONSTRAINT `courses_ibfk_1` FOREIGN KEY (`subject_id`) REFERENCES `subjects` (`id`);

--
-- Constraints for table `math_problems`
--
ALTER TABLE `math_problems`
  ADD CONSTRAINT `math_problems_ibfk_1` FOREIGN KEY (`topic_id`) REFERENCES `math_topics` (`id`);

--
-- Constraints for table `math_topics`
--
ALTER TABLE `math_topics`
  ADD CONSTRAINT `math_topics_ibfk_1` FOREIGN KEY (`grade_id`) REFERENCES `math_grades` (`id`);

--
-- Constraints for table `questions`
--
ALTER TABLE `questions`
  ADD CONSTRAINT `questions_ibfk_1` FOREIGN KEY (`course_id`) REFERENCES `courses` (`id`);

--
-- Constraints for table `quiz_answers`
--
ALTER TABLE `quiz_answers`
  ADD CONSTRAINT `quiz_answers_ibfk_1` FOREIGN KEY (`attempt_id`) REFERENCES `quiz_attempts` (`id`),
  ADD CONSTRAINT `quiz_answers_ibfk_2` FOREIGN KEY (`question_id`) REFERENCES `questions` (`id`);

--
-- Constraints for table `quiz_attempts`
--
ALTER TABLE `quiz_attempts`
  ADD CONSTRAINT `quiz_attempts_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `quiz_attempts_ibfk_2` FOREIGN KEY (`course_id`) REFERENCES `courses` (`id`);

--
-- Constraints for table `reviews`
--
ALTER TABLE `reviews`
  ADD CONSTRAINT `reviews_ibfk_1` FOREIGN KEY (`course_id`) REFERENCES `courses` (`id`),
  ADD CONSTRAINT `reviews_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `subjects`
--
ALTER TABLE `subjects`
  ADD CONSTRAINT `subjects_ibfk_1` FOREIGN KEY (`level_id`) REFERENCES `education_levels` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
