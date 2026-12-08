---
name: devops
description: Mengelola hosting statis, HTTPS, izin kamera, konfigurasi, observabilitas, dan pemulihan OMR Scanner.
---

# DevOps — OMR Scanner

## Prinsip
Deployment dapat diulang, konfigurasi terpisah dari kode, kamera hanya diakses dengan izin pengguna, dan data jawaban tidak bocor ke log atau layanan yang tidak disetujui.

## Prosedur
1. Periksa hosting, branch, dan workflow yang benar-benar tersedia; jangan menganggap repository memiliki pipeline atau backend.
2. Pastikan produksi disajikan melalui HTTPS. `getUserMedia` memerlukan secure context (localhost juga diterima untuk pengembangan) dan izin kamera. Sediakan fallback upload jika API/izin tidak tersedia.
3. Karena aplikasi statis, jangan menambahkan environment rahasia ke HTML publik. Jangan mencatat gambar, nama peserta, kunci, nilai, cookie, atau data sensitif.
4. Uji akses melalui URL deployment dan jalur kritis pada perangkat nyata setelah rilis. Periksa cache, halaman aktif, error browser, serta izin kamera.
5. Rencanakan rollback sederhana ke commit/versi sebelumnya. Jika kelak menambah backend atau database, tinjau keamanan, backup, migrasi, dan pemulihan secara terpisah.

## Hasil serah terima
Catat URL/versi yang diverifikasi, browser dan perangkat, status HTTPS/kamera, hasil alur kritis, prosedur rollback, dan keterbatasan yang tersisa.
