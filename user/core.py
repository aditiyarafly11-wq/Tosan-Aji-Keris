"""
user/core.py - logika data User (tanpa print/input).
Penanggung jawab: Fauzi
"""
from penyimpanan import DATA, id_baru, simpan
from galat import DataTidakValid, cek_ada, cek_tidak_dipakai

TABEL : str = "user"
ACUAN : list[tuple[str, str]] = [("transaksi", "id_user")]


def ambil_semua() -> dict[int, dict[str, str]]:
    return DATA[TABEL]


def ambil(id_user: int) -> dict[str, str]:
    return cek_ada(TABEL, id_user)


def validasi(data: dict[str, str], id_sendiri: int = 0) -> None:
    if not data["nama_lengkap"].strip() or not data["role"].strip():
        raise DataTidakValid("Nama lengkap dan role tidak boleh kosong.")
    if not data["no_hp"].isdigit() or not 10 <= len(data["no_hp"]) <= 15:
        raise DataTidakValid("No HP harus 10-15 digit angka.")
    for id_lain, info in DATA[TABEL].items():
        if id_lain != id_sendiri and info["username"] == data["username"]:
            raise DataTidakValid(f"Username '{data['username']}' sudah dipakai (ID {id_lain}).")


def tambah(data: dict[str, str]) -> int:
    validasi(data)
    id_user : int = id_baru(TABEL)
    DATA[TABEL][id_user] = dict(data)
    simpan(TABEL)
    return id_user


def ubah(id_user: int, data: dict[str, str]) -> None:
    ambil(id_user)
    validasi(data, id_user)
    DATA[TABEL][id_user].update(data)
    simpan(TABEL)


def hapus(id_user: int) -> None:
    ambil(id_user)
    cek_tidak_dipakai(id_user, ACUAN)
    del DATA[TABEL][id_user]
    simpan(TABEL)
