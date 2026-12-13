"""
kategori/core.py - logika data Kategori (tanpa print/input).
Penanggung jawab: Rafli
"""
from penyimpanan import DATA, id_baru, simpan
from galat import DataTidakValid, cek_ada, cek_tidak_dipakai

TABEL : str = "kategori"
ACUAN : list[tuple[str, str]] = [("produk", "id_kategori")]


def ambil_semua() -> dict[int, dict[str, str | bool]]:
    return DATA[TABEL]


def ambil(id_kategori: int) -> dict[str, str | bool]:
    return cek_ada(TABEL, id_kategori)


def validasi(nama_kategori: str) -> None:
    if not nama_kategori.strip():
        raise DataTidakValid("Nama kategori tidak boleh kosong.")


def tambah(nama_kategori: str, is_pusaka: bool) -> int:
    validasi(nama_kategori)
    id_kategori : int = id_baru(TABEL)
    DATA[TABEL][id_kategori] = {
        "nama_kategori" : nama_kategori.strip(),
        "is_pusaka" : is_pusaka
    }
    simpan(TABEL)
    return id_kategori


def ubah(id_kategori: int, nama_kategori: str, is_pusaka: bool) -> None:
    info = ambil(id_kategori)
    validasi(nama_kategori)
    info["nama_kategori"] = nama_kategori.strip()
    info["is_pusaka"] = is_pusaka
    simpan(TABEL)


def hapus(id_kategori: int) -> None:
    ambil(id_kategori)
    cek_tidak_dipakai(id_kategori, ACUAN)
    del DATA[TABEL][id_kategori]
    simpan(TABEL)
