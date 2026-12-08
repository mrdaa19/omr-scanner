# omr-scanner

Aplikasi web OMR berbahasa Indonesia untuk membantu guru memindai lembar jawaban pilihan ganda 50 soal melalui kamera langsung atau unggahan gambar. Hasil dapat ditinjau dan dikoreksi secara manual, disimpan ke rekap lokal, lalu diekspor.

## Fitur saat ini

- Pemindaian kamera dan pemrosesan batch gambar di browser.
- Kunci jawaban 50 soal, nilai, koreksi manual, rekap, dan ekspor CSV/XLSX/PNG.
- Kalibrasi lembar kosong dan pengaturan geometri untuk tiga kolom jawaban.
- Preferensi, rekap, dan model pembelajaran disimpan di `localStorage` browser; data tidak otomatis tersinkron ke perangkat lain.
- Aplikasi saat ini berupa satu halaman mandiri (`index.html`) dengan CSS dan JavaScript inline.

## Menjalankan lokal

Buka melalui server lokal, bukan `file://`, agar izin kamera bekerja pada browser yang mendukungnya:

```bash
python3 -m http.server 8000
```

Lalu buka `http://localhost:8000` di browser. Untuk akses kamera dari perangkat lain, gunakan hosting HTTPS. Izin kamera bergantung pada browser dan perangkat; jika kamera tidak tersedia, unggah foto dari HP atau komputer.

Tidak ada manifest paket, backend, atau test runner yang teridentifikasi saat ini.

## Alur singkat

1. Isi/periksa kunci jawaban dan nama mata pelajaran.
2. Pilih pemindaian kamera, unggah satu atau beberapa foto, atau gunakan simulasi.
3. Periksa hasil pada gambar; koreksi jawaban yang meragukan sebelum menyimpan.
4. Simpan ke Rekap, lalu tinjau dan ekspor hasil.

Akurasi bergantung pada kualitas foto, pencahayaan, posisi lembar, dan kecocokan format cetak. Selalu tinjau hasil otomatis sebelum memakai nilai sebagai hasil final.

## Catatan UX dan pengembangan

Versi sekarang menyediakan banyak kemampuan, tetapi pemula dapat kewalahan oleh kontrol kalibrasi, pengaturan sudut, sensitivitas, model pembelajaran, dan mode kamera yang muncul dalam satu alur. Prioritas UX yang disarankan:

1. Tambahkan alur awal bertahap: siapkan kunci → pilih kamera/unggah → pindai → tinjau → simpan/ekspor, dengan indikator langkah dan tombol kembali.
2. Sederhanakan tampilan awal; pindahkan pengaturan geometri, sensitivitas, template, dan model ke bagian “Pengaturan lanjutan” yang dapat dibuka saat dibutuhkan.
3. Beri petunjuk konkret untuk pencahayaan, fokus, posisi kertas, dan format lembar; tampilkan status kamera/izin serta tindakan pemulihan yang jelas.
4. Buat hasil yang perlu diperiksa mudah ditemukan: tampilkan jumlah jawaban kosong/ganda, tandai soal dengan keyakinan rendah, dan sediakan navigasi langsung ke soal tersebut. Jangan menyebut hasil otomatis sebagai pasti benar.
5. Tambahkan konfirmasi sebelum hapus/reset, tombol urungkan untuk koreksi, status penyimpanan yang persisten, serta opsi ekspor/cadangan yang mudah ditemukan.
6. Perkuat aksesibilitas: tab dengan semantik dan state ARIA lengkap, fokus keyboard yang terlihat, label eksplisit untuk kontrol, modal dengan fokus terkelola dan Escape, serta status yang diumumkan lewat `aria-live`. Jangan mengandalkan warna saja.
7. Uji ponsel kecil, pembesaran teks, keyboard, pembaca layar, kamera ditolak/tidak tersedia, gambar buruk, dan penyimpanan browser penuh.

**Batas perubahan pada branch ini:** peningkatan UX dicatat sebagai temuan dan rencana, tetapi `index.html` sengaja tidak diubah pada pass ini agar algoritme pemindaian dan kalibrasi yang kompleks tidak tersentuh tanpa perubahan kode yang dapat diuji dengan aman. Perubahan berikutnya sebaiknya dilakukan terpisah, bertahap, dengan regresi pada alur scan/upload/koreksi/ekspor.

## Skill untuk pengembangan

Skill khusus proyek tersedia di [`.github/skills/README.md`](.github/skills/README.md). Pilih skill sesuai pekerjaan; untuk perubahan UI gunakan `product-writer-designer` dan `qa`, dan untuk perubahan algoritme pemindaian sertakan verifikasi regresi yang memadai.
