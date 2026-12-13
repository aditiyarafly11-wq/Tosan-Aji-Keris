"""
transaksi_detail/core.py - logika Transaksi Detail + hitung harga & stok (tanpa print/input).
Kolom rumus (harga_dasar, persentase_total, harga_jual, subtotal) tidak disimpan.
Penanggung jawab: Fauzi
"""
from penyimpanan import DATA, id_baru, simpan
from galat import DataTidakValid, GalatAplikasi, cek_ada
from persentase_penyerahan.core import hitung_persentase_total
from produk.core import kurangi_stok, ubah_stok

TABEL : str = "transaksi_detail"


def ambil_semua() -> dict[int, dict[str, int]]:
    return DATA[TABEL]


def ambil(id_detail: int) -> dict[str, int]:
    return cek_ada(TABEL, id_detail)


def hitung_harga_dasar(id_detail: int) -> int:
    return cek_ada("produk", ambil(id_detail)["id_produk"])["harga_dasar"]


def hitung_persentase(id_detail: int) -> float:
    transaksi = cek_ada("transaksi", ambil(id_detail)["id_transaksi"])
    return hitung_persentase_total(transaksi["id_penyerahan"])


def hitung_harga_jual(id_detail: int) -> int:
    # harga_jual = round(harga_dasar x (1 + persentase_total))
    return round(hitung_harga_dasar(id_detail) * (1 + hitung_persentase(id_detail)))


def hitung_subtotal(id_detail: int) -> int:
    return ambil(id_detail)["jumlah"] * hitung_harga_jual(id_detail)


def tambah(id_transaksi: int, id_produk: int, jumlah: int) -> int:
    cek_ada("transaksi", id_transaksi)
    if jumlah <= 0:
        raise DataTidakValid("Jumlah harus lebih dari 0.")
    kurangi_stok(id_produk, jumlah)      # stok berkurang; ditolak bila stok 0
    id_detail : int = id_baru(TABEL)
    DATA[TABEL][id_detail] = {"id_transaksi" : id_transaksi, "id_produk" : id_produk, "jumlah" : jumlah}
    simpan(TABEL)
    return id_detail


def ubah(id_detail: int, id_transaksi: int, id_produk: int, jumlah: int) -> None:
    lama = ambil(id_detail)
    cek_ada("transaksi", id_transaksi)
    if jumlah <= 0:
        raise DataTidakValid("Jumlah harus lebih dari 0.")
    ubah_stok(lama["id_produk"], lama["jumlah"])          # kembalikan stok lama
    try:
        kurangi_stok(id_produk, jumlah)                   # ambil stok baru
    except GalatAplikasi:
        ubah_stok(lama["id_produk"], -lama["jumlah"])     # gagal: pulihkan stok
        raise
    lama.update({"id_transaksi" : id_transaksi, "id_produk" : id_produk, "jumlah" : jumlah})
    simpan(TABEL)


def hapus(id_detail: int) -> None:
    info = ambil(id_detail)
    ubah_stok(info["id_produk"], info["jumlah"])          # stok dikembalikan
    del DATA[TABEL][id_detail]
    simpan(TABEL)
