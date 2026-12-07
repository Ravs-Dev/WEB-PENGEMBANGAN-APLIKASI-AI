# UBBG AI Assistant

Asisten akademik berbasis Python, FastAPI, dan Gemini AI untuk membantu mahasiswa serta calon mahasiswa Universitas Bina Bangsa Getsempena (UBBG).

## Fitur

- Chat langsung dengan Gemini AI tanpa login atau membuat akun.
- Informasi program studi, akreditasi, PMB, KRS/OPENSIMKA, kalender akademik, beasiswa, dan layanan UBBG.
- Riwayat konteks percakapan selama sesi browser berjalan.
- Tampilan chat sederhana tanpa sidebar dan tanpa tombol pengelolaan chat di halaman utama.

Percakapan baru tidak dicatat ke tabel log chat oleh endpoint aplikasi.

## Menjalankan secara lokal

1. Buat virtual environment, aktifkan, lalu install dependensi dengan `pip install -r requirements.txt`.
2. Salin `.env.example` menjadi `.env` dan isi `GEMINI_API_KEY` dari https://aistudio.google.com/api-keys.
3. Jalankan `python run.py`. Di Windows, dapat menggunakan `start_server.bat`.
4. Buka http://127.0.0.1:8000.

## Pengujian

Jalankan `python -m unittest tests_smoke.py`.
