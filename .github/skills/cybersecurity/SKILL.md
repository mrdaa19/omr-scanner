---
name: cybersecurity
description: Meninjau keamanan dan privasi OMR Scanner secara defensif dalam repo dan lingkungan yang diizinkan.
---

# Cybersecurity — OMR Scanner

## Ruang lingkup
Review hanya kode, deployment, dan akun uji milik pemilik atau yang memiliki izin eksplisit. Tetapkan lingkup sebelum pengujian; gunakan data sintetis. Skill ini bukan panduan untuk menyerang situs atau pengguna lain.

## Prioritas review
- Data lembar, nama peserta, kunci jawaban, nilai, dan model lokal: minimisasi, retensi, ekspor, dan risiko perangkat bersama.
- Penyimpanan browser: jelaskan bahwa `localStorage` bukan sinkronisasi/backup dan dapat diakses oleh skrip dari origin yang sama; hindari menyimpan data yang tidak diperlukan.
- Unggah dan rendering gambar/nama file: batas ukuran/format, penanganan error, pelepasan object URL, dan escaping konten sebelum masuk DOM.
- Kamera: minta izin melalui browser, aktifkan hanya saat diminta, hentikan semua track saat selesai, dan jangan mengirim stream/gambar keluar tanpa persetujuan.
- Ekspor/share/clipboard: jelaskan data apa yang keluar dari browser, gunakan nama file aman, dan berikan status yang jujur.
- Hosting: HTTPS, dependency hygiene, kebijakan keamanan konten yang kompatibel dengan inline code jika dikelola, dan tidak ada secret di repository.

## Pelaporan
Untuk tiap temuan, laporkan lokasi dan kondisi, dampak, tingkat risiko beserta alasannya, mitigasi defensif, dan cara verifikasi aman. Redaksi data pribadi. Jangan melakukan bypass, enumerasi akun, eksploitasi target publik, atau pengujian destruktif.
