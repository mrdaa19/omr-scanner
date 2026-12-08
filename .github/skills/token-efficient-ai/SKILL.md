---
name: token-efficient-ai
description: Menjaga sesi AI untuk OMR Scanner tetap fokus, hemat konteks, aman, dan dapat diverifikasi.
---

# Token-Efficient AI — OMR Scanner

## Sebelum mulai
1. Rumuskan satu hasil, lingkup file, kriteria selesai, dan batasan. Pecah pekerjaan besar menjadi bagian yang dapat direview.
2. Baca file dan dokumentasi relevan saja, tetapi jangan melewatkan alur OMR yang berdampak pada hasil.
3. Jangan masukkan nama siswa, gambar lembar, kunci rahasia, nilai nyata, kredensial, atau data sensitif ke prompt. Gunakan contoh minimal sintetis.

## Selama bekerja
- Minta perubahan terkecil yang memenuhi kriteria dan identifikasi fungsi/state terkait sebelum menyentuh kode.
- Pertahankan tes/verifikasi penting. Hemat konteks bukan alasan melewatkan regresi atau menutupi ketidakpastian.
- Jangan gabungkan perubahan UI dengan perubahan algoritme scan tanpa kebutuhan dan persetujuan yang jelas.
- Kelompokkan panggilan independen bila sesuai; hindari pencarian/hasil yang sama berulang kali.
- Jika konteks membesar, catat checkpoint: tujuan, file, keputusan, verifikasi, blocker, langkah berikut.

## Penutupan
Laporkan ringkas perubahan, file/perilaku, pemeriksaan yang benar-benar dijalankan, hasil, risiko, dan langkah berikut. Jangan menyatakan deployment atau tes browser berhasil jika tidak dilakukan.
