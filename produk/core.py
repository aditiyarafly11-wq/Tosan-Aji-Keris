"""
produk/core.py - logika data Produk + pengelolaan stok (tanpa print/input).
Penanggung jawab: Rafli
"""
from penyimpanan import DATA, id_baru, simpan
from galat import DataTidakValid, StokHabis, cek_ada, cek_tidak_dipakai

TABEL : str = "produk"
ACUAN : list[tuple[str, str]] = [("transaksi_detail", "id_produk")]


def ambil_semua() -> dict[int, dict[str, int | str | bool | None]]:
    return DATA[TABEL]


def ambil(id_produk: int) -> dict[str, int | str | bool | None]:
    return cek_ada(TABEL, id_produk)


def validasi(data: dict, id_sendiri: int = 0) -> None:
    cek_ada("kategori", data["id_kategori"])
    if not data["nama_produk"].strip():
        raise DataTidakValid("Nama produk tidak boleh kosong.")
    if data["harga_dasar"] <= 0 or data["stok"] < 0:
        raise DataTidakValid("Harga harus > 0 dan stok tidak boleh negatif.")
    if data["jumlah_luk"] is not None and data["jumlah_luk"] < 0:
        raise DataTidakValid("Jumlah luk tidak boleh negatif.")
    for id_lain, info in DATA[TABEL].items():
        if id_lain != id_sendiri and info["kode_katalog"] == data["kode_katalog"]:
            raise DataTidakValid(f"Kode katalog sudah dipakai produk ID {id_lain}.")


def tambah(data: dict) -> int:
    validasi(data)
    id_produk : int = id_baru(TABEL)
    DATA[TABEL][id_produk] = dict(data)
    simpan(TABEL)
    return id_produk


def ubah(id_produk: int, data: dict) -> None:
    ambil(id_produk)
    validasi(data, id_produk)
    DATA[TABEL][id_produk].update(data)
    simpan(TABEL)


def hapus(id_produk: int) -> None:
    ambil(id_produk)
    cek_tidak_dipakai(id_produk, ACUAN)
    del DATA[TABEL][id_produk]
    simpan(TABEL)


def ubah_stok(id_produk: int, selisih: int) -> None:
    ambil(id_produk)["stok"] += selisih
    simpan(TABEL)


def kurangi_stok(id_produk: int, jumlah: int) -> None:
    info = ambil(id_produk)
    if not info["active"]:
        raise DataTidakValid(f"Produk '{info['nama_produk']}' tidak aktif.")
    if info["stok"] <= 0:
        raise StokHabis(f"Stok '{info['nama_produk']}' habis (0), transaksi ditolak.")
    if info["stok"] < jumlah:
        raise StokHabis(f"Stok '{info['nama_produk']}' hanya {info['stok']}, diminta {jumlah}.")
    ubah_stok(id_produk, -jumlah)
