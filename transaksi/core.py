"""
transaksi/core.py - logika data Transaksi (tanpa print/input).
Kolom rumus total dihitung dari jumlah subtotal detail transaksi.
Penanggung jawab: Fauzi
"""
from datetime import date
from penyimpanan import DATA, id_baru, simpan
from galat import DataTidakValid, cek_ada, cek_tidak_dipakai
from transaksi_detail.core import hitung_subtotal

TABEL : str = "transaksi"
ACUAN : list[tuple[str, str]] = [("transaksi_detail", "id_transaksi")]


def ambil_semua() -> dict[int, dict[str, int | str]]:
    return DATA[TABEL]


def ambil(id_transaksi: int) -> dict[str, int | str]:
    return cek_ada(TABEL, id_transaksi)


def hitung_total(id_transaksi: int) -> int:
    # total = jumlah subtotal semua detail milik transaksi tsb
    total : int = 0
    for id_detail, info in DATA["transaksi_detail"].items():
        if info["id_transaksi"] == id_transaksi:
            total += hitung_subtotal(id_detail)
    return total


def validasi(data: dict, baru: bool = False) -> None:
    cek_ada("user", data["id_user"])
    cek_ada("kategori_penyerahan", data["id_penyerahan"])
    metode = cek_ada("metode_pembayaran", data["id_metode"])
    if baru and not metode["aktif"]:
        raise DataTidakValid(f"Metode '{metode['nama_metode']}' sedang tidak aktif.")
    if not data["nama_pelanggan"].strip() or not data["kota_pelanggan"].strip():
        raise DataTidakValid("Nama dan kota pelanggan tidak boleh kosong.")
    try:
        date.fromisoformat(data["tanggal"])
    except ValueError:
        raise DataTidakValid("Tanggal harus berformat YYYY-MM-DD (contoh 2026-12-12).")


def tambah(data: dict) -> int:
    validasi(data, baru=True)
    id_transaksi : int = id_baru(TABEL)
    DATA[TABEL][id_transaksi] = dict(data)
    simpan(TABEL)
    return id_transaksi


def ubah(id_transaksi: int, data: dict) -> None:
    ambil(id_transaksi)
    validasi(data)
    DATA[TABEL][id_transaksi].update(data)
    simpan(TABEL)


def hapus(id_transaksi: int) -> None:
    ambil(id_transaksi)
    cek_tidak_dipakai(id_transaksi, ACUAN)
    del DATA[TABEL][id_transaksi]
    simpan(TABEL)
