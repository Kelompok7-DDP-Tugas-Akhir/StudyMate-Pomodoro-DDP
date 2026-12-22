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
