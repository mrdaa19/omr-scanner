---
name: authorized-web-reverse-engineering
description: Mendokumentasikan aplikasi web OMR Scanner milik sendiri atau yang secara eksplisit diizinkan tanpa melewati kontrol akses.
---

# Authorized Web Reverse Engineering — OMR Scanner

## Otorisasi wajib
Batasi analisis pada repository dan deployment milik sendiri atau aset dengan izin eksplisit. Catat target, lingkungan (utamakan lokal/staging), akun uji, batas tindakan, dan jendela waktu bila menyentuh layanan berjalan.

## Alur analisis aman
1. Mulai dari source `index.html`, README, konfigurasi deployment yang disanitasi, serta browser devtools pada sesi/akun uji milik sendiri.
2. Petakan tab Scan/Batch, Kunci, Rekap; catat input, perubahan state, penyimpanan lokal, izin kamera, serta format ekspor yang terlihat.
3. Pisahkan fakta teramati, hipotesis, dan pertanyaan. Gunakan gambar serta data sintetis; jangan mengambil data pengguna lain atau memanggil endpoint di luar izin.
4. Untuk review keamanan, tetap pada repositori/staging yang diizinkan dan gunakan skill `cybersecurity`. Hindari operasi destruktif dan beban layanan yang tidak perlu.

## Batas
Tujuan analisis adalah dokumentasi, interoperabilitas, debugging, dan perbaikan aplikasi yang sah. Dilarang melewati login/izin, mengakses data privat, menyalin IP/data pihak lain, atau memindai target publik tanpa izin.
