# OMR Realtime & Batch Scanner 50 Soal - SMK Karya Bhakti Brebes

Aplikasi pemindai lembar jawaban pilihan ganda 50 soal (SAS Ganjil 2026/2027) dengan arsitektur **Hybrid (Frontend Mandiri + Opsional Backend Python OpenCV)**.

## Struktur Folder

- `index.html` — Aplikasi web utama (100% mandiri, mendukung Foto & Batch Multi-Upload, Live Kamera Realtime, Kotak Individual per Nomor & Opsi Hijau/Merah, Kalibrasi Lembar Kosong, Koreksi Sentuh Langsung + Self-Learning, dan Ekspor `.xlsx`/`.csv`/`.png`).
- `manifest.json` & `sw.js` — Konfigurasi PWA agar dapat diinstal di layar utama HP Android/iOS.
- `vercel.json` — Konfigurasi deployment statis & izin kamera HTTPS untuk Vercel.
- `backend/` — Server Python FastAPI + OpenCV (`CLAHE + Homography Warp + Directional Diagonal Kernel`) untuk pemrosesan citra tingkat lanjut (deploy di Railway/Render).

---

## 1. Cara Push ke GitHub (Termux / PC)

Ekstrak seluruh isi ZIP ini ke dalam satu folder, lalu jalankan perintah berikut di dalam folder tersebut:

```bash
git init -b main
git add .
git commit -m "Initial deploy OMR Scanner 50 Soal SMK Karya Bhakti Brebes"
git remote add origin https://github.com/USERNAME_ANDA/omr-scanner-smk-kb.git
git push -u origin main
```

---

## 2. Cara Deploy Frontend ke Vercel (HTTPS Gratis)

1. Buka [vercel.com/new](https://vercel.com/new) dan login menggunakan akun GitHub Anda.
2. Pilih repository `omr-scanner-smk-kb` lalu klik **Import**.
3. Biarkan **Framework Preset** pada `Other` dan **Root Directory** pada `./`, lalu klik **Deploy**.
4. Dalam ~20 detik, Vercel memberikan link `https://omr-scanner-smk-kb.vercel.app` yang sudah mendukung **Live Kamera Realtime**.

---

## 3. Cara Deploy Backend OpenCV ke Railway (Opsional)

1. Buka [railway.app](https://railway.app) → **New Project → Deploy from GitHub repo** → pilih `omr-scanner-smk-kb`.
2. Masuk ke **Settings → Source → Root Directory**, ubah menjadi `/backend`.
3. Masuk ke **Settings → Networking → Generate Domain** untuk mendapatkan URL `https://...up.railway.app`.
4. Buka aplikasi OMR Anda di Vercel, tempel URL Railway tersebut pada kolom **Backend OpenCV (Opsional)** di Tab 1, lalu klik **Cek Server**.
