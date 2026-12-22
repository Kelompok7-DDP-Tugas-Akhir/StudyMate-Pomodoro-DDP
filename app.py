import base64
from pathlib import Path
import time
import streamlit as st
from logika import (
    BelajarReguler,
    BelajarIntensif,
    SesiBelajar,
    validasi_input_sesi,
    hitung_total_statistik,
    hitung_sisa_target_menit,
    durasi_fokus_efektif,
    evaluasi_target,
    rekap_per_matkul,
    filter_riwayat_matkul,
)

# --- KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="StudyMate - Pomodoro Timer",
    page_icon="assets/logostudymatepreview.png",
    layout="centered",
)

# --- CUSTOM CSS (Gaya Minimalis Mirip StudyStream / StudiTimer) ---
st.markdown("""
    <style>
    .brand-header {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 12px;
        margin: 8px 0 18px 0;
    }
    .brand-logo {
        width: 365px;
        height: 365px;
        object-fit: cover;
        padding: 2px;
    }
    .brand-title {
        font-size: 2rem;
        font-weight: 700;
        color: #f8fafc;
        line-height: 1;
    }
    .stApp {
        background: radial-gradient(circle at top, #1b2238 0%, #0d101b 100%);
        color: #f8fafc;
    }
    .timer-display {
        font-size: 7rem;
        font-weight: 800;
        text-align: center;
        letter-spacing: 4px;
        margin: 10px 0px;
        color: #ffffff;
        text-shadow: 0 4px 25px rgba(255, 255, 255, 0.15);
        font-family: 'Segoe UI', Roboto, monospace;
    }
    .status-subtitle {
        text-align: center;
        font-size: 1.15rem;
        color: #cbd5e1;
        margin-bottom: 25px;
    }
    .glass-card {
        background: rgba(255, 255, 255, 0.06);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 16px;
        padding: 18px 22px;
        margin-top: 20px;
        backdrop-filter: blur(10px);
    }
    div.stButton > button {
        border-radius: 999px;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    </style>
""", unsafe_allow_html=True)

# --- INISIALISASI SESSION STATE ---
if "mode" not in st.session_state:
    st.session_state.mode = "Focus"  # Focus, Short Break, Long Break
if "focus_preset" not in st.session_state:
    st.session_state.focus_preset = "Reguler (25 mnt)"
if "durasi_menit" not in st.session_state:
    st.session_state.durasi_menit = {"Focus": 25, "Short Break": 5, "Long Break": 15}
if "durasi_sesi_aktif" not in st.session_state:
    st.session_state.durasi_sesi_aktif = 25
if "sisa_detik" not in st.session_state:
    st.session_state.sisa_detik = 25 * 60
if "berjalan" not in st.session_state:
    st.session_state.berjalan = False
if "riwayat" not in st.session_state:
    st.session_state.riwayat = []
if "target_jam" not in st.session_state:
    st.session_state.target_jam = 2.0
if "batasi_target" not in st.session_state:
    st.session_state.batasi_target = True
if "matkul_aktif" not in st.session_state:
    st.session_state.matkul_aktif = ""


# --- FUNGSI BANTU ---
def gambar_ke_base64(path_gambar: str) -> str | None:
    file_path = Path(path_gambar)
    if not file_path.exists():
        return None
    data = file_path.read_bytes()
    ext = file_path.suffix.lstrip(".").lower()
    mime = "jpeg" if ext in ("jpg", "jpeg") else ext
    return f"data:image/{mime};base64,{base64.b64encode(data).decode()}"


def hitung_durasi_mode(mode_target: str, total_fokus_saat_ini: int) -> int:
    preset = st.session_state.durasi_menit[mode_target]
    if mode_target != "Focus":
        return preset
    sisa = hitung_sisa_target_menit(total_fokus_saat_ini, st.session_state.target_jam)
    return durasi_fokus_efektif(preset, sisa, st.session_state.batasi_target)


def ganti_mode(mode_baru: str, total_fokus_saat_ini: int | None = None):
    if total_fokus_saat_ini is None:
        _, total_fokus_saat_ini, _ = hitung_total_statistik(st.session_state.riwayat)
    st.session_state.mode = mode_baru
    st.session_state.berjalan = False
    durasi = hitung_durasi_mode(mode_baru, total_fokus_saat_ini)
    if mode_baru == "Focus":
        st.session_state.durasi_sesi_aktif = durasi
    st.session_state.sisa_detik = durasi * 60


def simpan_sesi_otomatis():
    """Menyimpan sesi fokus yang selesai/di-skip ke riwayat sesuai durasi efektif."""
    mk = st.session_state.matkul_aktif
    durasi = st.session_state.durasi_sesi_aktif
    valid, _ = validasi_input_sesi(mk, durasi)
    if valid:
        if durasi == 25:
            sesi = BelajarReguler(mk, "Selesai via Timer")
        elif durasi == 50:
            sesi = BelajarIntensif(mk, "Selesai via Timer")
        else:
            sesi = SesiBelajar(mk, durasi, st.session_state.durasi_menit["Short Break"], "Selesai via Timer")
        st.session_state.riwayat.append(sesi.to_dict())


# --- HEADER & NAVIGASI MODE (Focus | Short Break | Long Break) ---
logo_uri = gambar_ke_base64("assets/logostudymate.png")
if logo_uri:
    logo_html = f"<img src='{logo_uri}' class='brand-logo' alt='Logo StudyMate'>"
else:
    logo_html = "<span style='font-size:1.8rem;'>⏱️</span>"

st.markdown(
    f"""
    <div class='brand-header'>
        {logo_html}
    </div>
    """,
    unsafe_allow_html=True,
)

total_sesi, total_fokus, total_istirahat = hitung_total_statistik(st.session_state.riwayat)
sisa_target_menit = hitung_sisa_target_menit(total_fokus, st.session_state.target_jam)
persen, status_target = evaluasi_target(total_fokus, st.session_state.target_jam)

# Sinkronkan durasi Focus saat timer belum berjalan
if st.session_state.mode == "Focus" and not st.session_state.berjalan:
    durasi_baru = hitung_durasi_mode("Focus", total_fokus)
    if durasi_baru != st.session_state.durasi_sesi_aktif:
        st.session_state.durasi_sesi_aktif = durasi_baru
        st.session_state.sisa_detik = durasi_baru * 60

col_m1, col_m2, col_m3 = st.columns(3)
with col_m1:
    if st.button("Focus", use_container_width=True, type="primary" if st.session_state.mode == "Focus" else "secondary"):
        ganti_mode("Focus", total_fokus)
        st.rerun()
with col_m2:
    if st.button("Short Break", use_container_width=True, type="primary" if st.session_state.mode == "Short Break" else "secondary"):
        ganti_mode("Short Break", total_fokus)
        st.rerun()
with col_m3:
    if st.button("Long Break", use_container_width=True, type="primary" if st.session_state.mode == "Long Break" else "secondary"):
        ganti_mode("Long Break", total_fokus)
        st.rerun()

# --- TAMPILAN ANGKA TIMER BESAR ---
menit, detik = divmod(st.session_state.sisa_detik, 60)
st.markdown(f"<div class='timer-display'>{menit:02d}:{detik:02d}</div>", unsafe_allow_html=True)

if st.session_state.mode == "Focus" and st.session_state.batasi_target and sisa_target_menit == 0:
    sub_teks = "Target harian sudah tercapai! Matikan batas target di Pengaturan jika ingin lanjut."
elif (
    st.session_state.mode == "Focus"
    and st.session_state.batasi_target
    and st.session_state.durasi_sesi_aktif < st.session_state.durasi_menit["Focus"]
):
    sub_teks = f"Fokus **{st.session_state.matkul_aktif}** disesuaikan ke sisa target (**{st.session_state.durasi_sesi_aktif} mnt**)."
else:
    pesan_sub = {
        "Focus": f"Sedang fokus belajar : {st.session_state.matkul_aktif}" if st.session_state.matkul_aktif else "Waktunya fokus belajar!",
        "Short Break": "Istirahat sebentar. Alihkan pandangan dari layar.",
        "Long Break": "Istirahat panjang! Regangkan badan dan minum air.",
    }
    sub_teks = pesan_sub[st.session_state.mode]
st.markdown(f"<div class='status-subtitle'>{sub_teks}</div>", unsafe_allow_html=True)

# --- TOMBOL KONTROL (Start/Pause, Reset, Skip) ---
terkunci_target = (
    st.session_state.mode == "Focus"
    and st.session_state.batasi_target
    and st.session_state.sisa_detik <= 0
)

c1, c2, c3 = st.columns([2, 1, 1])
with c1:
    label_btn = "⏸ Pause" if st.session_state.berjalan else "▶ Start"
    if st.button(label_btn, use_container_width=True, type="primary", disabled=terkunci_target):
        st.session_state.berjalan = not st.session_state.berjalan
        st.rerun()
with c2:
    if st.button("↻ Reset", use_container_width=True):
        ganti_mode(st.session_state.mode, total_fokus)
        st.rerun()
with c3:
    if st.button("⏭ Skip", use_container_width=True):
        if st.session_state.mode == "Focus":
            if st.session_state.durasi_sesi_aktif > 0:
                simpan_sesi_otomatis()
            ganti_mode("Short Break", total_fokus)
        else:
            ganti_mode("Focus", total_fokus)
        st.rerun()

# --- KARTU TUGAS AKTIF & STATISTIK SINGKAT (Mirip StudyStream) ---
st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
t_col1, t_col2 = st.columns([2, 1])
with t_col1:
    st.session_state.matkul_aktif = st.text_input(
        "Mata kuliah / tugas yang sedang dikerjakan:",
        value=st.session_state.matkul_aktif,
        placeholder="Contoh: Dasar-Dasar Pemrograman",
    )
with t_col2:
    st.markdown(
        f"<div style='text-align:right; padding-top:28px; color:#94a3b8; font-size:0.9rem;'>"
        f"<b>{total_sesi}</b> sesi • <b>{total_fokus}m</b> fokus hari ini</div>",
        unsafe_allow_html=True,
    )
st.progress(persen / 100)

if persen >= 100:
    icon_file = "assets/trophy.png"
elif persen >= 50:
    icon_file = "assets/fire.png"
else:
    icon_file = "assets/muscle.png"

icon_uri = gambar_ke_base64(icon_file)
link_html = (
    f'<a href="#fokus"><img src="{icon_uri}" width="25" style="vertical-align:middle; margin-left:4px;"></a>'
    if icon_uri else ""
)
st.markdown(
    f"<small style='color:#94a3b8;'>Target harian: {st.session_state.target_jam} jam ({persen}%) — {status_target} {link_html}</small>",
    unsafe_allow_html=True,
)
st.markdown("</div>", unsafe_allow_html=True)

# --- PENGATURAN & REKAP (Dibuat ringkas di dalam Expander agar tidak mengganggu Timer) ---
setting_uri = gambar_ke_base64("assets/settings.png")
setting_img = (
    f'<img src="{setting_uri}" width="20" style="vertical-align:middle; margin-right:6px;">'
    if setting_uri else ""
)
st.markdown(
    f'<div style="margin-top:10px; font-weight:600; color:#f8fafc;">'
    f'{setting_img}Pengaturan Timer (Reguler / Intensif)</div>',
    unsafe_allow_html=True,
)
with st.expander("Buka pengaturan timer"):
    p1, p2 = st.columns(2)
    with p1:
        preset = st.radio("Mode Belajar", ["Reguler (25 mnt)", "Intensif (50 mnt)"], horizontal=True)
        if preset != st.session_state.focus_preset:
            st.session_state.focus_preset = preset
            if "Reguler" in preset:
                st.session_state.durasi_menit["Focus"] = 25
                st.session_state.durasi_menit["Short Break"] = 5
            else:
                st.session_state.durasi_menit["Focus"] = 50
                st.session_state.durasi_menit["Short Break"] = 10
            ganti_mode(st.session_state.mode, total_fokus)
            st.rerun()
    with p2:
        target_baru = st.number_input(
            "Target Jam Belajar Harian",
            min_value=0.5,
            max_value=12.0,
            value=st.session_state.target_jam,
            step=0.5,
        )
        if target_baru != st.session_state.target_jam:
            st.session_state.target_jam = target_baru
            if st.session_state.mode == "Focus" and not st.session_state.berjalan:
                ganti_mode("Focus", total_fokus)
            st.rerun()

    batasi_baru = st.checkbox(
        "Sesuaikan durasi fokus otomatis dengan sisa target harian",
        value=st.session_state.batasi_target,
    )
    if batasi_baru != st.session_state.batasi_target:
        st.session_state.batasi_target = batasi_baru
        if st.session_state.mode == "Focus" and not st.session_state.berjalan:
            ganti_mode("Focus", total_fokus)
        st.rerun()

riwayat_uri = gambar_ke_base64("assets/riwayat.png")
riwayat_img = (
    f'<img src="{riwayat_uri}" width="20" style="vertical-align:middle; margin-right:6px;">'
    if riwayat_uri else ""
)
st.markdown(
    f'<div style="margin-top:10px; font-weight:600; color:#f8fafc;">'
    f'{riwayat_img}Ringkasan & Riwayat Sesi Hari Ini</div>',
    unsafe_allow_html=True,
)
with st.expander("Buka detail riwayat"):
    if not st.session_state.riwayat:
        st.info("Belum ada sesi yang selesai. Mulai timer fokus pertamamu!")
    else:
        rekap = rekap_per_matkul(st.session_state.riwayat)
        st.write("**Rekap per Mata Kuliah:**")
        st.table([{"Mata Kuliah": mk, "Total Fokus (Menit)": mnt} for mk, mnt in rekap.items()])

        keyword = st.text_input("Cari / filter riwayat berdasarkan mata kuliah:")
        hasil_filter = filter_riwayat_matkul(st.session_state.riwayat, keyword)
        st.dataframe(hasil_filter, use_container_width=True)

# --- LOGIKA COUNTDOWN LIVE ---
if st.session_state.berjalan and st.session_state.sisa_detik > 0:
    time.sleep(1)
    st.session_state.sisa_detik -= 1
    st.rerun()
elif st.session_state.berjalan and st.session_state.sisa_detik == 0:
    st.session_state.berjalan = False
    if st.session_state.mode == "Focus":
        simpan_sesi_otomatis()
        st.balloons()
        st.success(f"Sesi fokus {st.session_state.matkul_aktif} selesai! Waktunya istirahat.")
        ganti_mode("Short Break", total_fokus)
    else:
        st.info("Waktu istirahat habis! Siap kembali fokus?")
        ganti_mode("Focus", total_fokus)
    time.sleep(1.5)
    st.rerun()
