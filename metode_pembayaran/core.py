"""
metode_pembayaran/core.py - logika data Metode Pembayaran (tanpa print/input).
Penanggung jawab: Rafli
"""
from penyimpanan import DATA, id_baru, simpan
from galat import DataTidakValid, cek_ada, cek_tidak_dipakai

TABEL : str = "metode_pembayaran"
ACUAN : list[tuple[str, str]] = [("transaksi", "id_metode")]


def ambil_semua() -> dict[int, dict[str, str | bool]]:
    return DATA[TABEL]


def ambil(id_metode: int) -> dict[str, str | bool]:
    return cek_ada(TABEL, id_metode)


def validasi(nama_metode: str, id_sendiri: int = 0) -> None:
    if not nama_metode.strip():
        raise DataTidakValid("Nama metode tidak boleh kosong.")
    for id_lain, info in DATA[TABEL].items():
        if id_lain != id_sendiri and info["nama_metode"].lower() == nama_metode.strip().lower():
            raise DataTidakValid(f"Metode '{nama_metode}' sudah ada (ID {id_lain}).")


def tambah(nama_metode: str, aktif: bool) -> int:
    validasi(nama_metode)
    id_metode : int = id_baru(TABEL)
    DATA[TABEL][id_metode] = {"nama_metode" : nama_metode.strip(), "aktif" : aktif}
    simpan(TABEL)
    return id_metode


def ubah(id_metode: int, nama_metode: str, aktif: bool) -> None:
    info = ambil(id_metode)
    validasi(nama_metode, id_metode)
    info["nama_metode"] = nama_metode.strip()
    info["aktif"] = aktif
    simpan(TABEL)


def hapus(id_metode: int) -> None:
    ambil(id_metode)
    cek_tidak_dipakai(id_metode, ACUAN)
    del DATA[TABEL][id_metode]
    simpan(TABEL)
