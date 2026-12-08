# Skills untuk pengembangan OMR Scanner

Panduan ini diadaptasi dari kumpulan skill `mrdaa19/LIMS-APP` dan disesuaikan untuk `omr-scanner`, aplikasi HTML/CSS/JavaScript satu halaman. Skill adalah panduan kerja, bukan runtime dependency.

## Pilih skill

- `project-manager` — rencana, prioritas, kriteria penerimaan, dan keputusan rilis.
- `fullstack-developer` — perubahan HTML, CSS, JavaScript, dan alur browser.
- `devops` — hosting statis, HTTPS, izin kamera, konfigurasi, dan pemulihan.
- `qa` — regresi scanner, perangkat/browser, aksesibilitas, dan ekspor.
- `cybersecurity` — review defensif atas kode, data lokal, dan batas privasi.
- `database-engineer` — desain penyimpanan/migrasi jika kelak ada backend; saat ini tidak ada database server.
- `product-writer-designer` — UX, aksesibilitas, dan microcopy bahasa Indonesia.
- `authorized-web-reverse-engineering` — dokumentasi aplikasi milik sendiri atau yang memiliki izin eksplisit.
- `token-efficient-ai` — sesi agent yang fokus dan efisien tanpa mengurangi verifikasi.

## Alur kerja bersama

1. Pahami tujuan pengguna, jalur scan/upload, asumsi format lembar, serta dampak pada koreksi dan rekap sebelum mengubah kode.
2. Definisikan kriteria penerimaan yang terlihat dan kasus tepi (gambar tidak terbaca, jawaban kosong/ganda, izin kamera, penyimpanan gagal, ekspor).
3. Buat perubahan terkecil; jaga kompatibilitas browser dan jangan mengubah algoritme OMR, threshold, kalibrasi, atau skema data secara insidental.
4. Verifikasi dengan data sintetis serta browser/perangkat yang relevan. Jangan mengklaim tes atau deployment berhasil bila tidak dijalankan.
5. Laporkan berkas dan perilaku yang berubah, hasil pemeriksaan, risiko akurasi/privasi, serta pekerjaan lanjutan.

## Konteks OMR Scanner

- Entry point: `index.html`; gaya dan JavaScript berada inline. Repository saat ini tidak menunjukkan package manager, backend, atau test runner.
- OMR dan rekap berjalan di browser. `localStorage` digunakan untuk kunci, rekap, template, dan model; jangan mengasumsikan data tersedia lintas browser/perangkat.
- Kamera menggunakan API browser dan memerlukan secure context (localhost atau HTTPS) serta izin pengguna. Sediakan fallback upload.
- Penilaian otomatis dapat keliru. Koreksi manusia dan peninjauan hasil tetap bagian dari alur, terutama untuk jawaban kosong/ganda atau foto berkualitas rendah.
- Perlakukan nama siswa, lembar jawaban, kunci, dan nilai sebagai data sensitif. Gunakan data sintetis dan minimalkan data yang disimpan/dibagikan.

## Batas keselamatan

Review keamanan dan reverse engineering dibatasi pada repo, deployment, akun uji, dan aset yang pemiliknya memberi izin. Jangan mencoba bypass kontrol akses, menguji target pihak lain, mengumpulkan data nyata, atau memasukkan data pribadi/rahasia ke prompt, log, tangkapan layar, fixture, maupun commit.
