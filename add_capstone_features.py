import subprocess

sql_commands = """
USE `db_tanaman_herbal`;

-- --------------------------------------------------------
-- 5. TABEL USERS (Autentikasi & Otorisasi Pengguna)
-- --------------------------------------------------------
CREATE TABLE IF NOT EXISTS `users` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `nama` VARCHAR(100) NOT NULL COMMENT 'Nama lengkap pengguna',
    `email` VARCHAR(150) NOT NULL UNIQUE COMMENT 'Alamat email aktif',
    `password` VARCHAR(255) NOT NULL COMMENT 'Password terenkripsi (bcrypt)',
    `role` ENUM('admin', 'user') NOT NULL DEFAULT 'user' COMMENT 'Hak akses pengguna',
    `no_telepon` VARCHAR(20) NULL COMMENT 'Nomor WhatsApp / telepon',
    `foto_profil` VARCHAR(255) NULL COMMENT 'Path URL foto profil',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX `idx_email` (`email`),
    INDEX `idx_role` (`role`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Tabel akun pengguna dan admin';

-- --------------------------------------------------------
-- 6. TABEL TANAMAN_FAVORIT (Bookmark / Simpan Tanaman)
-- --------------------------------------------------------
CREATE TABLE IF NOT EXISTS `tanaman_favorit` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL,
    `tanaman_id` INT NOT NULL,
    `catatan_pribadi` VARCHAR(255) NULL COMMENT 'Catatan kecil pengguna untuk tanaman ini',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY `uq_user_tanaman` (`user_id`, `tanaman_id`),
    INDEX `idx_tf_user` (`user_id`),
    INDEX `idx_tf_tanaman` (`tanaman_id`),
    CONSTRAINT `fk_tf_user` FOREIGN KEY (`user_id`) 
        REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT `fk_tf_tanaman` FOREIGN KEY (`tanaman_id`) 
        REFERENCES `tanaman` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Daftar tanaman favorit yang disimpan user';

-- --------------------------------------------------------
-- 7. TABEL RIWAYAT_PENCARIAN (Search History & Analytics)
-- --------------------------------------------------------
CREATE TABLE IF NOT EXISTS `riwayat_pencarian` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NULL COMMENT 'ID user (NULL jika pengunjung/tamu belum login)',
    `keyword` VARCHAR(255) NOT NULL COMMENT 'Kata kunci pencarian',
    `total_hasil` INT NOT NULL DEFAULT 0 COMMENT 'Jumlah tanaman yang ditemukan',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX `idx_rp_keyword` (`keyword`),
    INDEX `idx_rp_user` (`user_id`),
    CONSTRAINT `fk_rp_user` FOREIGN KEY (`user_id`) 
        REFERENCES `users` (`id`) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Log riwayat pencarian untuk analitik khasiat populer';

-- --------------------------------------------------------
-- 8. TABEL ULASAN_TANAMAN (Testimoni & Pengalaman Warga)
-- --------------------------------------------------------
CREATE TABLE IF NOT EXISTS `ulasan_tanaman` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL,
    `tanaman_id` INT NOT NULL,
    `rating` TINYINT NOT NULL DEFAULT 5 COMMENT 'Rating efektivitas herbal 1-5',
    `komentar` TEXT NOT NULL COMMENT 'Pengalaman warga dalam mengolah dan merasakan khasiatnya',
    `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX `idx_ut_tanaman` (`tanaman_id`),
    INDEX `idx_ut_user` (`user_id`),
    CONSTRAINT `fk_ut_user` FOREIGN KEY (`user_id`) 
        REFERENCES `users` (`id`) ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT `fk_ut_tanaman` FOREIGN KEY (`tanaman_id`) 
        REFERENCES `tanaman` (`id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='Testimoni dan ulasan khasiat tanaman dari warga';

-- --------------------------------------------------------
-- SEED DATA DEFAULT (Users, Favorit, dan Ulasan Awal)
-- --------------------------------------------------------
-- Password hash: '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi' adalah bcrypt dari 'password'
INSERT IGNORE INTO `users` (`id`, `nama`, `email`, `password`, `role`, `no_telepon`) VALUES
(1, 'Administrator TOGA', 'admin@toga.id', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'admin', '081234567890'),
(2, 'Eky Mahasiswa UMT', 'eky@umt.ac.id', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'admin', '081298765432'),
(3, 'Warga Rawabuntu', 'warga@gmail.com', '$2y$10$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi', 'user', '085712345678');

-- Sample bookmark favorit untuk user
INSERT IGNORE INTO `tanaman_favorit` (`user_id`, `tanaman_id`, `catatan_pribadi`) VALUES
(2, 2, 'Kunyit sangat bagus untuk lambung & imun'),
(2, 8, 'Temulawak untuk nafsu makan anak'),
(3, 14, 'Jahe merah hangat untuk batuk flu');

-- Sample riwayat pencarian
INSERT INTO `riwayat_pencarian` (`user_id`, `keyword`, `total_hasil`) VALUES
(2, 'lambung maag', 4),
(3, 'batuk flu', 6),
(NULL, 'diabetes', 12);

-- Sample ulasan warga
INSERT IGNORE INTO `ulasan_tanaman` (`user_id`, `tanaman_id`, `rating`, `komentar`) VALUES
(3, 2, 5, 'Saya minum rebusan kunyit pagi hari, asam lambung berangsur membaik dalam 3 hari.'),
(2, 14, 5, 'Jahe merah diseduh madu hangat sangat ampuh saat batuk malam hari.');
"""

with open("add_capstone_features.sql", "w", encoding="utf-8") as f:
    f.write(sql_commands)

print("File add_capstone_features.sql berhasil dibuat.")
