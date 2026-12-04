"""
Basis pengetahuan terverifikasi untuk UBBG Academyc Assistent.
Seluruh data bersumber dari portal resmi Universitas Bina Bangsa Getsempena (bbg.ac.id).
"""

from typing import Any

UBBG_PROFILE = {
    "nama": "Universitas Bina Bangsa Getsempena (UBBG)",
    "alamat": "Jl. Tanggul Krueng Lamnyong No. 34, Rukoh, Kec. Syiah Kuala, Kota Banda Aceh, Provinsi Aceh 23112",
    "website": "https://bbg.ac.id/",
    "portal_opensimka": "https://opensimka.bbg.ac.id",
    "portal_pmb": "https://camaba.bbg.ac.id/prodi",
    "portal_baa": "https://baa.bbg.ac.id/kalender-akademik/",
    "portal_birmas": "https://birmas.bbg.ac.id/layanan-beasiswa/",
    "portal_library": "https://library.bbg.ac.id/",
    "kontak_baa": "+62 852-6033-5881 (baa@bbg.ac.id)",
    "kontak_birmas": "+62 895-1841-0662 (birmas@bbg.ac.id)",
    "kontak_sipenmaru": "0823-2121-1883",
    "email_library": "library@bbg.ac.id",
}

FAKULTAS_PRODI = [
    {
        "fakultas": "Fakultas Keguruan dan Ilmu Pendidikan (FKIP)",
        "url": "https://fkip.bbg.ac.id/",
        "prodi": [
            {"nama": "S1 Pendidikan Bahasa dan Sastra Aceh", "akreditasi": "Terakreditasi (prodi baru)", "url": "https://pbsa.bbg.ac.id"},
            {"nama": "S1 Pendidikan Bahasa Indonesia", "akreditasi": "Unggul", "url": "https://penbi.bbg.ac.id"},
            {"nama": "S1 Pendidikan Bahasa Inggris", "akreditasi": "Unggul", "url": "https://pbi.bbg.ac.id"},
            {"nama": "S1 Pendidikan Guru Pendidikan Anak Usia Dini (PG-PAUD)", "akreditasi": "B", "url": "https://pgpaud.bbg.ac.id"},
            {"nama": "S1 Pendidikan Guru Sekolah Dasar (PGSD)", "akreditasi": "Unggul", "url": "https://pgsd.bbg.ac.id"},
            {"nama": "S1 Pendidikan Ilmu Pengetahuan Alam", "akreditasi": "Baik", "url": "https://penipa.bbg.ac.id"},
            {"nama": "S1 Pendidikan Jasmani", "akreditasi": "Baik Sekali", "url": "https://penjas.bbg.ac.id"},
            {"nama": "S1 Pendidikan Matematika", "akreditasi": "Unggul", "url": "https://pmat.bbg.ac.id"},
            {"nama": "S1 Pendidikan Seni Pertunjukan", "akreditasi": "Baik", "url": "https://pseni.bbg.ac.id"},
            {"nama": "Pendidikan Profesi Guru (PPG)", "akreditasi": "Terakreditasi", "url": "https://ppg.bbg.ac.id"},
        ],
    },
    {
        "fakultas": "Fakultas Sains, Teknologi dan Ilmu Kesehatan (FSTIK)",
        "url": "https://fstik.bbg.ac.id/",
        "prodi": [
            {"nama": "S1 Ilmu Komputer", "akreditasi": "Baik Sekali", "url": "https://ilkom.bbg.ac.id"},
            {"nama": "S1 Kebidanan", "akreditasi": "Unggul", "url": "https://bidan.bbg.ac.id"},
            {"nama": "S1 Keperawatan", "akreditasi": "Baik Sekali", "url": "https://ners.bbg.ac.id"},
            {"nama": "Pendidikan Profesi Bidan", "akreditasi": "Unggul", "url": "https://bidan.bbg.ac.id"},
            {"nama": "Pendidikan Profesi Ners", "akreditasi": "Terakreditasi", "url": "https://ners.bbg.ac.id"},
        ],
    },
    {
        "fakultas": "Sekolah Pascasarjana (SPs)",
        "url": "https://sps.bbg.ac.id/",
        "prodi": [
            {"nama": "S2 Pendidikan Dasar", "akreditasi": "Terakreditasi", "url": "https://pendas.bbg.ac.id"},
            {"nama": "S2 Pendidikan Jasmani", "akreditasi": "Terakreditasi (prodi baru)", "url": "https://sps.bbg.ac.id/"},
        ],
    },
]

PMB_INFO = {
    "url": "https://camaba.bbg.ac.id/prodi",
    "jalur_pendaftaran": [
        "Program Sarjana (Reguler)",
        "Program Rekognisi Pembelajaran Lampau (RPL)",
        "Program Profesi (PPG, Profesi Bidan, Profesi Ners)",
        "Program Pascasarjana (S2 & S3)",
    ],
    "beasiswa_fasilitas": [
        "Info Beasiswa KIP Kuliah",
        "Info Asrama Mahasiswa",
    ],
    "sekretariat_sipenmaru": "0823-2121-1883",
}

PANDUAN_AKADEMIK = {
    "krs_khs": {
        "judul": "Pengisian KRS, KHS & Portal OPENSIMKA",
        "url_opensimka": "https://opensimka.bbg.ac.id",
        "ringkasan": (
            "Portal OPENSIMKA (https://opensimka.bbg.ac.id) adalah sistem informasi akademik resmi UBBG "
            "untuk mengakses biodata mahasiswa, mengisi dan memperbaiki KRS online, serta melihat KHS dan transkrip nilai. "
            "Mahasiswa baru dibimbing oleh Dosen Wali dan mengikuti jadwal pengisian maupun masa revisi KRS di Kalender Akademik."
        ),
        "sumber": "https://bbg.ac.id/opensimka/",
    },
    "skripsi_sidang": {
        "judul": "Alur Seminar Proposal, Sidang Skripsi/Tesis & Yudisium",
        "ringkasan": (
            "Pendaftaran Seminar Proposal Skripsi, Seminar Hasil Magister/Tesis, dan Sidang Sarjana "
            "dilakukan melalui tautan resmi pada laman Layanan Administrasi Akademik BAA UBBG "
            "sesuai periode pendaftaran tiap semester (Tahap I & II)."
        ),
        "sumber": "https://baa.bbg.ac.id/kalender-akademik/",
    },
    "cuti_pindah": {
        "judul": "Pengajuan Cuti Kuliah & Pindah Prodi/PT",
        "ringkasan": (
            "Pengajuan cuti kuliah, pindah program studi (PS), maupun penerimaan mahasiswa pindahan/transfer "
            "memiliki batas akhir di setiap semester Ganjil/Genap sebagaimana tercantum pada Kalender Akademik BAA."
        ),
        "sumber": "https://baa.bbg.ac.id/kalender-akademik/",
    },
}

KALENDER_AKADEMIK = {
    "tahun_akademik": "2026/2027",
    "sumber_pdf": "https://file.bbg.ac.id/cabinet/academic-calendar/Kalender-Akademik.pdf",
    "laman_baa": "https://baa.bbg.ac.id/kalender-akademik/",
    "agenda_utama": [
        "Pembayaran SPP Tahap I (Semester Ganjil & Genap)",
        "Registrasi dan pengisian KRS online melalui OPENSIMKA",
        "Masa revisi/perubahan/pembatalan mata kuliah di KRS",
        "Batas akhir pengajuan cuti kuliah, pindah prodi, dan mahasiswa pindahan/transfer",
        "Matrikulasi & Kuliah Perdana Mahasiswa Baru TA 2026/2027",
        "Pendaftaran Sidang Sarjana Periode I & II serta Yudisium",
        "Pelaporan PDDIKTI & Jadwal Semester Pendek (SP)",
    ],
    "catatan": "Untuk tanggal detail per kegiatan, rujuk dokumen resmi SK Kalender Akademik TA 2026/2027 di baa.bbg.ac.id.",
}

BEASISWA_UKM = {
    "sumber": "https://birmas.bbg.ac.id/layanan-beasiswa/",
    "kontak_birmas": "+62 895-1841-0662 (birmas@bbg.ac.id)",
    "daftar_beasiswa": [
        "Beasiswa KIP Kuliah",
        "Beasiswa Yayasan",
        "Beasiswa BPSDM",
        "Beasiswa Unggulan",
        "Beasiswa UKT",
        "Beasiswa Tahfizh",
        "Beasiswa Bantuan Khusus & Bidikmisi",
    ],
    "daftar_ukm": [
        "UKM Pemrograman & UKM Jaringan",
        "UKM Jurnalistik & UKM Multimedia",
        "UKM Tari (Sanggar Getsempena) & UKM Paduan Suara/Band",
        "UKM Lembaga Dakwah Kampus (LDK)",
        "UKM ONMIPA CLUB & UKM INSIDER (NUDC, KDMI, PILMAPRES)",
        "UKM Great Talent, UKM Akademia Muda, UKM Sejarah & Budaya Aceh",
        "UKM Hapkido & UKM Panahan",
    ],
}

LIBRARY_INFO = {
    "nama": "Pusat Perpustakaan UBBG",
    "url": "https://library.bbg.ac.id/",
    "email": "library@bbg.ac.id",
    "layanan": [
        "Pencarian & peminjaman koleksi buku cetak maupun koleksi online eksternal",
        "Form usulan pengadaan buku baru bagi sivitas akademika",
        "Akses SOP, pedoman, dan informasi keanggotaan perpustakaan",
    ],
}

SURAT_LEGALISIR_SOP = {
    "sumber_baa": "https://baa.bbg.ac.id/",
    "sop_surat_aktif": "https://baa.bbg.ac.id/download/sop-permohonan-surat-aktif/",
    "sop_legalisir": "https://baa.bbg.ac.id/download/sop-legalisir-ijazah-dan-surat/",
    "sop_indeks": "https://baa.bbg.ac.id/sop/",
    "layanan": [
        "Permohonan Surat Aktif Kuliah (bisa ambil langsung di kampus atau kirim via kurir)",
        "Surat Keterangan Lulus/Alumni (tersedia opsi kirim via kurir)",
        "Legalisir Ijazah/Transkrip & Leges Akreditasi (ambil di kampus atau kirim via kurir)",
        "Pembuatan Surat Izin Penelitian & Surat Survey Awal/Observasi",
    ],
}


def tool_get_prodi_info(fakultas_query: str = "") -> dict[str, Any]:
    q = fakultas_query.strip().lower()
    if not q or q in ("all", "semua"):
        return {"success": True, "sumber": "https://bbg.ac.id/fakultas-dan-prodi/", "data": FAKULTAS_PRODI}
    matched = []
    for fak in FAKULTAS_PRODI:
        if q in fak["fakultas"].lower():
            matched.append(fak)
        else:
            prodis = [p for p in fak["prodi"] if q in p["nama"].lower()]
            if prodis:
                matched.append({"fakultas": fak["fakultas"], "url": fak["url"], "prodi": prodis})
    return {
        "success": True,
        "sumber": "https://bbg.ac.id/fakultas-dan-prodi/",
        "data": matched if matched else FAKULTAS_PRODI,
    }


def tool_get_pmb_info() -> dict[str, Any]:
    return {"success": True, "profil_kampus": UBBG_PROFILE, "pmb": PMB_INFO}


def tool_get_academic_guide(topic: str = "") -> dict[str, Any]:
    t = topic.strip().lower()
    if not t:
        return {"success": True, "data": PANDUAN_AKADEMIK}
    if any(k in t for k in ("krs", "khs", "opensimka", "nilai", "transkrip")):
        return {"success": True, "data": PANDUAN_AKADEMIK["krs_khs"]}
    if any(k in t for k in ("skripsi", "sidang", "proposal", "tesis", "yudisium")):
        return {"success": True, "data": PANDUAN_AKADEMIK["skripsi_sidang"]}
    if any(k in t for k in ("cuti", "pindah", "transfer")):
        return {"success": True, "data": PANDUAN_AKADEMIK["cuti_pindah"]}
    return {"success": True, "data": PANDUAN_AKADEMIK}


def tool_get_academic_calendar() -> dict[str, Any]:
    return {"success": True, "data": KALENDER_AKADEMIK}


def tool_get_beasiswa_ukm() -> dict[str, Any]:
    return {"success": True, "data": BEASISWA_UKM}


def tool_get_library_info() -> dict[str, Any]:
    return {"success": True, "data": LIBRARY_INFO}


def tool_get_surat_legalisir_sop() -> dict[str, Any]:
    return {"success": True, "data": SURAT_LEGALISIR_SOP}


def tool_get_campus_contacts() -> dict[str, Any]:
    return {"success": True, "data": UBBG_PROFILE}
