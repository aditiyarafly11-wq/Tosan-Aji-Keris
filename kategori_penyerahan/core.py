"""
kategori_penyerahan/core.py - logika data Kategori Penyerahan (tanpa print/input).
Penanggung jawab: Reffal
"""
from penyimpanan import DATA, id_baru, simpan
from galat import DataTidakValid, cek_ada, cek_tidak_dipakai

TABEL : str = "kategori_penyerahan"
ACUAN : list[tuple[str, str]] = [
    ("persentase_penyerahan", "id_penyerahan"),
    ("transaksi", "id_penyerahan")
]


def ambil_semua() -> dict[int, dict[str, str]]:
    return DATA[TABEL]


def ambil(id_penyerahan: int) -> dict[str, str]:
    return cek_ada(TABEL, id_penyerahan)


def validasi(nama_penyerahan: str) -> None:
    if not nama_penyerahan.strip():
        raise DataTidakValid("Nama penyerahan tidak boleh kosong.")


def tambah(nama_penyerahan: str) -> int:
    validasi(nama_penyerahan)
    id_penyerahan : int = id_baru(TABEL)
    DATA[TABEL][id_penyerahan] = {"nama_penyerahan" : nama_penyerahan.strip()}
    simpan(TABEL)
    return id_penyerahan


def ubah(id_penyerahan: int, nama_penyerahan: str) -> None:
    info = ambil(id_penyerahan)
    validasi(nama_penyerahan)
    info["nama_penyerahan"] = nama_penyerahan.strip()
    simpan(TABEL)


def hapus(id_penyerahan: int) -> None:
    ambil(id_penyerahan)
    cek_tidak_dipakai(id_penyerahan, ACUAN)
    del DATA[TABEL][id_penyerahan]
    simpan(TABEL)
