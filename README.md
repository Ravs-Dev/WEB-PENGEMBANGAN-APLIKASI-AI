# UBBG Academyc Assistent

Chatbot asisten akademik berbasis **Python (FastAPI)** dan **Gemini AI** untuk membantu mahasiswa maupun calon mahasiswa **Universitas Bina Bangsa Getsempena (UBBG)** Banda Aceh.

## Fitur Utama
- **Informasi Fakultas, Program Studi & Akreditasi UBBG** (FKIP, FSTIK, dan Sekolah Pascasarjana) — sumber: [bbg.ac.id/fakultas-dan-prodi](https://bbg.ac.id/fakultas-dan-prodi/)
- **Informasi Pendaftaran Mahasiswa Baru (PMB / SIPENMARU)** — sumber: [camaba.bbg.ac.id](https://camaba.bbg.ac.id/prodi)
- **Panduan Administrasi Akademik** (KRS/Opensimka, KHS, cuti kuliah, seminar proposal, sidang skripsi/tesis, surat aktif kuliah) — sumber: [baa.bbg.ac.id](https://baa.bbg.ac.id/kalender-akademik/)
- **Kalender Akademik UBBG TA 2026/2027** — sumber: [Kalender Akademik UBBG](https://file.bbg.ac.id/cabinet/academic-calendar/Kalender-Akademik.pdf)
- **Tanya-Jawab Umum Mahasiswa** menggunakan **Gemini AI Tool Calling**
- **Tombol Cek Koneksi API Key** langsung di antarmuka web untuk mendeteksi error `400/401/403/429`

## Cara Menjalankan di Lokal

1. **Buat virtual environment & install dependensi:**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS / Linux:
   source .venv/bin/activate

   pip install -r requirements.txt
   ```

2. **Siapkan file `.env`:**
   Salin `.env.example` menjadi `.env`, lalu isi `GEMINI_API_KEY` dengan API Key dari [Google AI Studio](https://aistudio.google.com/api-keys).

3. **Jalankan server:**
   ```bash
   python run.py
   ```
   *(Di Windows, bisa juga klik 2× `start_server.bat` setelah menginstall `requirements.txt`.)*

4. **Buka di browser:**
   Akses `http://127.0.0.1:8000`
