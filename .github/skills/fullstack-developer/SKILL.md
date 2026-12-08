---
name: fullstack-developer
description: Merancang atau mengubah UI dan perilaku browser OMR Scanner dengan menjaga alur scan, koreksi, rekap, dan ekspor.
---

# Full-stack Developer — OMR Scanner

## Sebelum mengubah kode
- Baca alur terkait di `index.html`; identifikasi state, penyimpanan, event handler, dan fungsi OMR yang terdampak.
- Tetapkan acceptance criteria dan browser/perangkat target. Jangan menambah framework atau dependency tanpa alasan.
- Bedakan perubahan presentasi dari perubahan algoritme. Jangan mengubah threshold, posisi kolom, koreksi otomatis, atau rumus nilai saat hanya memperbaiki UX.

## Implementasi
- Buat perubahan kecil dan konsisten dengan vanilla HTML/CSS/JavaScript proyek.
- Validasi tipe/ukuran file dan kegagalan API browser; berikan fallback saat kamera, clipboard, share, atau penyimpanan tidak tersedia.
- Pastikan kontrol bisa digunakan dengan keyboard dan sentuhan, label terhubung, fokus terlihat, serta status loading/kosong/berhasil/gagal dapat dipahami.
- Jaga integritas koreksi manual dan data rekap. Minta konfirmasi untuk hapus/reset; jelaskan data tersimpan di browser ini dan sediakan ekspor/cadangan.
- Gunakan DOM APIs dan encoding yang sesuai; jangan menaruh konten file/nama pengguna secara mentah ke HTML. Hindari mengirim data lembar/nilai ke layanan eksternal.

## Verifikasi dan serah terima
Jalankan pemeriksaan yang tersedia. Jika belum ada test runner, jelaskan pemeriksaan manual yang dilakukan dan usulkan tes terarah. Laporkan efek pada scan/upload, simpan/koreksi, ekspor, browser, privasi, serta risiko yang belum diuji.
