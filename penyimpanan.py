"""
penyimpanan.py - penyimpanan data ke 9 file JSON di folder data/.
DATA adalah satu dictionary besar: nama tabel -> {id (int) -> baris (dict)}.
Key JSON selalu string, jadi diubah kembali ke int saat dimuat.
"""
import json
from copy import deepcopy
from pathlib import Path
from data_awal import DATA_AWAL

FOLDER_DATA : Path = Path(__file__).parent / "data"
DATA : dict[str, dict[int, dict]] = {}


def jalur(nama: str) -> Path:
    return FOLDER_DATA / f"{nama}.json"


def simpan(nama: str) -> None:
    FOLDER_DATA.mkdir(exist_ok=True)
    with open(jalur(nama), "w", encoding="utf-8") as berkas:
        json.dump(DATA[nama], berkas, indent=2, ensure_ascii=False)


def muat(nama: str) -> str | None:
    # mengembalikan pesan pemberitahuan bila terpaksa memakai data awal
    try:
        with open(jalur(nama), encoding="utf-8") as berkas:
            mentah = json.load(berkas)
        DATA[nama] = {int(kunci): isi for kunci, isi in mentah.items()}
        return None
    except FileNotFoundError:
        pesan = f"{nama}.json belum ada -> dibuat dari data awal."
    except json.JSONDecodeError:
        pesan = f"{nama}.json rusak (format JSON salah) -> dipulihkan dari data awal."
    except (ValueError, AttributeError):
        pesan = f"{nama}.json isinya tidak sesuai (key bukan angka) -> dipulihkan."
    DATA[nama] = deepcopy(DATA_AWAL[nama])
    simpan(nama)
    return pesan


def muat_semua() -> list[str]:
    pesan : list[str] = []
    for nama in DATA_AWAL:
        hasil = muat(nama)
        if hasil is not None:
            pesan.append(hasil)
    return pesan


def id_baru(nama: str) -> int:
    return max(DATA[nama], default=0) + 1
