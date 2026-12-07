# UBBG AI Assistant

Asisten akademik berbasis **Python, FastAPI, dan Gemini AI** untuk membantu mahasiswa serta calon mahasiswa Universitas Bina Bangsa Getsempena (UBBG), Banda Aceh.

## Fitur

- Chat langsung dengan Gemini AI tanpa perlu login atau membuat akun.
- Jawaban seputar program studi, akreditasi, PMB, KRS/OPENSIMKA, kalender akademik, beasiswa, dan layanan UBBG.
- Riwayat konteks percakapan selama sesi chat berjalan.
- **Reset** untuk memulai topik baru tanpa menghapus pesan yang sudah tampil.
- **Unduh** untuk menyimpan percakapan sebagai file TXT.
- **Hapus** untuk membersihkan percakapan dari tampilan browser.
- Tombol salin pada jawaban AI.

Percakapan baru tidak dicatat ke tabel log chat oleh endpoint aplikasi. Tombol Hapus membersihkan percakapan yang sedang tampil di browser; data log lama dari versi sebelumnya tidak ikut dihapus.

## Menjalankan secara lokal

1. Buat virtual environment dengan perintah python -m venv .venv, aktifkan environment, lalu jalankan pip install -r requirements.txt.
2. Salin file .env.example menjadi .env, lalu isi GEMINI_API_KEY dengan API key dari Google AI Studio: https://aistudio.google.com/api-keys.
3. Jalankan server dengan python run.py. Di Windows, start_server.bat juga dapat digunakan setelah dependensi terpasang.
4. Buka http://127.0.0.1:8000 di browser.

## Pengujian

Jalankan python -m unittest tests_smoke.py.
