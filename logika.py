from datetime import datetime


# --- KONSEP OOP: Class Induk & Turunan ---
class SesiBelajar:
    def __init__(self, matkul: str, durasi_fokus: int, durasi_istirahat: int, catatan: str = ""):
        self.matkul = matkul
        self.durasi_fokus = durasi_fokus          # dalam menit
        self.durasi_istirahat = durasi_istirahat  # dalam menit
        self.catatan = catatan
        self.waktu_selesai = datetime.now().strftime("%H:%M")

    def to_dict(self) -> dict:
        return {
            "matkul": self.matkul,
            "mode": "Custom",
            "durasi_fokus": self.durasi_fokus,
            "durasi_istirahat": self.durasi_istirahat,
            "catatan": self.catatan,
            "waktu": self.waktu_selesai,
        }


class BelajarReguler(SesiBelajar):
    def __init__(self, matkul: str, catatan: str = ""):
        super().__init__(matkul, durasi_fokus=25, durasi_istirahat=5, catatan=catatan)

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["mode"] = "Reguler (25/5)"
        return data


class BelajarIntensif(SesiBelajar):
    def __init__(self, matkul: str, catatan: str = ""):
        super().__init__(matkul, durasi_fokus=50, durasi_istirahat=10, catatan=catatan)

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["mode"] = "Intensif (50/10)"
        return data


# --- FUNGSI VALIDASI & PENGOLAHAN DATA ---
def validasi_input_sesi(matkul: str, durasi_fokus: int) -> tuple[bool, str]:
    if not matkul or matkul.strip() == "":
        return False, "Nama mata kuliah tidak boleh kosong."
    if durasi_fokus <= 0:
        return False, "Durasi fokus harus lebih dari 0 menit."
    return True, "Valid"

def hitung_total_statistik(riwayat: list) -> tuple[int, int, int]:
    """Mengembalikan (total_sesi, total_menit_fokus, total_menit_istirahat)"""
    total_sesi = len(riwayat)
    total_fokus = sum(item["durasi_fokus"] for item in riwayat)
    total_istirahat = sum(item["durasi_istirahat"] for item in riwayat)
    return total_sesi, total_fokus, total_istirahat

def hitung_sisa_target_menit(total_menit_fokus: int, target_jam: float) -> int:
    """Menghitung sisa menit fokus sebelum melewati target harian."""
    if target_jam <= 0:
        return 0
    target_menit = int(round(target_jam * 60))
    return max(target_menit - total_menit_fokus, 0)

def durasi_fokus_efektif(durasi_preset: int, sisa_menit: int, batasi_target: bool = True) -> int:
    """Menyesuaikan durasi fokus ke sisa target harian agar tidak melebihi target."""
    if not batasi_target:
        return durasi_preset
    return min(durasi_preset, max(sisa_menit, 0))

def evaluasi_target(total_menit_fokus: int, target_jam: float) -> tuple[float, str]:
    """Menghitung persentase dan status pencapaian target harian."""
    if target_jam <= 0:
        return 0.0, "Target belum diatur"
    target_menit = target_jam * 60
    persen = min((total_menit_fokus / target_menit) * 100, 100.0)
    if persen >= 100:
        status = "Target Tercapai!"
    elif persen >= 50:
        status = "Setengah Jalan, Semangat!"
    else:
        status = "Terus Fokus, Kamu Bisa!"
    return round(persen, 1), status

def rekap_per_matkul(riwayat: list) -> dict:
    """Mengelompokkan dan menjumlahkan total menit fokus per mata kuliah."""
    rekap = {}
    for item in riwayat:
        mk = item["matkul"].strip().title()
        rekap[mk] = rekap.get(mk, 0) + item["durasi_fokus"]
    return rekap

def filter_riwayat_matkul(riwayat: list, kata_kunci: str) -> list:
    """Mencari riwayat sesi berdasarkan kata kunci mata kuliah."""
    if not kata_kunci or kata_kunci.strip() == "":
        return riwayat
    keyword = kata_kunci.strip().lower()
    return [item for item in riwayat if keyword in item["matkul"].lower()]
