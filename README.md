<p align="center">
  <img src="assets/logostudymate.png" alt="Logo StudyMate" width="240" />
</p>

<h1 align="center">StudyMate - Pomodoro Timer</h1>

<p align="center">
  Aplikasi pengatur waktu belajar berbasis teknik <strong>Pomodoro</strong> yang dibangun dengan <strong>Python</strong> dan <strong>Streamlit</strong>.<br />
  <em>Tugas Akhir Mata Kuliah Dasar-Dasar Pemrograman (DDP) — Kelompok 7</em>
</p>

---

## Fitur Utama

- **Timer Pomodoro Interaktif** — Mendukung mode **Focus**, **Short Break**, dan **Long Break** dengan hitungan mundur langsung (*live countdown*) serta tombol **Start/Pause**, **Reset**, dan **Skip**.
- **Mode Belajar Fleksibel**
  - **Reguler**: 25 menit fokus / 5 menit istirahat singkat.
  - **Intensif**: 50 menit fokus / 10 menit istirahat singkat.
- **Target Belajar Harian** — Atur target jam belajar harian (`0.5`–`12.0` jam) lengkap dengan *progress bar*, indikator pencapaian, dan opsi penyesuaian otomatis durasi fokus sesuai sisa target harian.
- **Pencatatan & Riwayat Sesi** — Menyimpan sesi fokus yang selesai secara otomatis berdasarkan mata kuliah/tugas, dilengkapi tabel rekap total fokus per mata kuliah dan fitur pencarian/filter riwayat.
- **Penerapan OOP di Python** — Menggunakan konsep pewarisan (*inheritance*) melalui class induk `SesiBelajar` dan class turunan `BelajarReguler` serta `BelajarIntensif`.

## Struktur Proyek

```text
StudyMate-Pomodoro-DDP/
├── app.py               # Antarmuka pengguna (UI) Streamlit & kontrol timer
├── logika.py            # Logika OOP sesi belajar, validasi, dan statistik
├── requirements.txt     # Daftar dependensi Python
└── assets/              # Logo dan ikon antarmuka aplikasi
    ├── logostudymate.png
    ├── logostudymatepreview.png
    ├── fire.png
    ├── muscle.png
    ├── riwayat.png
    ├── settings.png
    └── trophy.png
```

## Prasyarat

- **Python 3.10** atau lebih baru
- **pip** (Python package manager)

## Cara Menjalankan Secara Lokal

1. **Clone repositori**

   ```bash
   git clone https://github.com/Kelompok7-DDP-Tugas-Akhir/StudyMate-Pomodoro-DDP.git
   cd StudyMate-Pomodoro-DDP
   ```

2. **(Opsional) Buat dan aktifkan virtual environment**

   ```bash
   python -m venv venv
   ```

   - **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     source venv/bin/activate
     ```

3. **Install dependensi**

   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan aplikasi Streamlit**

   ```bash
   streamlit run app.py
   ```

5. Buka URL lokal yang tampil di terminal (umumnya `http://localhost:8501`).

## Cara Menggunakan Aplikasi

1. Masukkan nama **mata kuliah / tugas** yang sedang dikerjakan pada kolom input.
2. Pilih mode timer (**Focus**, **Short Break**, atau **Long Break**).
3. Buka bagian **Pengaturan Timer** jika ingin mengganti preset (**Reguler** / **Intensif**), mengubah **Target Jam Belajar Harian**, atau mengaktifkan/menonaktifkan penyesuaian otomatis sisa target.
4. Klik **Start** untuk memulai timer. Sesi fokus yang selesai akan tercatat otomatis di bagian **Ringkasan & Riwayat Sesi Hari Ini**.

## Kontributor

**Kelompok 7 — Tugas Akhir DDP**

- [@ariqalghiffari](https://github.com/ariqalghiffari)
- [@akmalnarayan08](https://github.com/akmalnarayan08)
- [@naylasyahputri58-netizen](https://github.com/naylasyahputri58-netizen)
- [@pandulinggar](https://github.com/PanduLgg)
