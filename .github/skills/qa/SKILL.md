---
name: qa
description: Menguji scan OMR, koreksi, rekap, ekspor, aksesibilitas, dan kompatibilitas browser dengan data sintetis.
---

# QA — OMR Scanner

## Pendekatan
Uji dari perspektif guru dan integritas nilai. Mulai dari kriteria penerimaan dan alur yang benar-benar ada; jangan menyimpulkan akurasi hanya dari satu lembar.

## Cakupan
- Kunci: 50 jawaban, input massal, kunci kosong/lengkap, skala nilai, dan perubahan kunci setelah scan.
- Gambar: upload satu/banyak, file rusak atau format tidak didukung, resolusi berbeda, rotasi, blur, pencahayaan rendah, miring, serta template kalibrasi.
- Deteksi: jawaban benar/salah, kosong/ganda, tanda tipis/silang, koreksi manual, reset koreksi, kolom yang bergeser, dan hasil confidence rendah. Pakai gambar sintetis/lembar uji yang disetujui.
- Kamera: izin diberikan/ditolak, HTTPS vs `file://`, perangkat tanpa kamera, kamera berhenti, fokus/gerakan, serta mode auto-capture.
- Data: refresh tab, `localStorage` tidak tersedia/penuh, rekap berulang, edit/hapus, ekspor CSV/XLSX/PNG, salin/share, dan tidak ada data yang hilang diam-diam.
- UI: ponsel dan desktop, keyboard, fokus, pembaca layar, zoom teks, kontras, pesan error, dialog, dan area sentuh.

## Eksekusi
Identifikasi perintah tes dari repo sebelum menjalankan. Saat belum ada runner, lakukan checklist manual terarah dan dokumentasikan browser/perangkat, input sintetis, hasil aktual vs harapan, serta batas pengujian. Jangan memakai data siswa nyata atau tes destruktif pada data pengguna.

## Kriteria rilis
Tidak ada bug kritis integritas nilai yang belum diputuskan; koreksi dan ekspor terverifikasi; aksesibilitas/error states diperiksa; dan klaim akurasi dibatasi oleh bukti yang tersedia.
