"""
transaksi_detail/view.py - tampilan & input modul Transaksi Detail.
Penanggung jawab: Fauzi
"""
from transaksi_detail import core
from menu import jalankan_menu
from utils import format_persen, format_rupiah, input_angka, input_ya_tidak


def tampilkan_transaksi_detail() -> None:
    data = core.ambil_semua()
    print(f"\nDAFTAR TRANSAKSI DETAIL: \n")
    print(f"{'ID':<3} | {'Trx':^3} | {'Produk':^6} | {'Jml':^3} | {'Harga Dasar':>13} | {'Persen':>7} | {'Harga Jual':>13} | {'Subtotal':>13}")
    print("-" * 84)
    if not data:
        print("Data transaksi detail masih kosong.")
    else:
        for id_detail, info in data.items():
            dasar : int = core.hitung_harga_dasar(id_detail)
            persen : float = core.hitung_persentase(id_detail)
            jual : int = core.hitung_harga_jual(id_detail)
            sub : int = core.hitung_subtotal(id_detail)
            print(f"{id_detail:<3} | {info['id_transaksi']:^3} | {info['id_produk']:^6} | {info['jumlah']:^3} | {format_rupiah(dasar):>13} | {format_persen(persen):>7} | {format_rupiah(jual):>13} | {format_rupiah(sub):>13}")


def tambah_transaksi_detail(id_transaksi: int | None = None) -> None:
    if id_transaksi is None:
        id_transaksi = input_angka("ID transaksi")
    id_produk : int = input_angka("ID produk")
    jumlah : int = input_angka("Jumlah")
    id_detail : int = core.tambah(id_transaksi, id_produk, jumlah)
    print(f"Item ditambahkan (ID {id_detail}), subtotal {format_rupiah(core.hitung_subtotal(id_detail))}. Stok produk berkurang.")


def ubah_transaksi_detail() -> None:
    id_detail : int = input_angka("ID detail yang diubah")
    lama = core.ambil(id_detail)
    id_transaksi : int = input_angka("ID transaksi", lama["id_transaksi"])
    id_produk : int = input_angka("ID produk", lama["id_produk"])
    jumlah : int = input_angka("Jumlah", lama["jumlah"])
    core.ubah(id_detail, id_transaksi, id_produk, jumlah)
    print("Transaksi detail berhasil diubah (stok disesuaikan).")


def hapus_transaksi_detail() -> None:
    id_detail : int = input_angka("ID detail yang dihapus")
    core.ambil(id_detail)
    if input_ya_tidak(f"Yakin menghapus detail ID {id_detail}? Stok akan dikembalikan"):
        core.hapus(id_detail)
        print("Transaksi detail berhasil dihapus, stok dikembalikan.")
    else:
        print("Penghapusan dibatalkan.")


def menu_transaksi_detail() -> None:
    jalankan_menu("Kelola Transaksi Detail", {
        "1" : ("Tampilkan transaksi detail", tampilkan_transaksi_detail),
        "2" : ("Tambah item ke transaksi", tambah_transaksi_detail),
        "3" : ("Ubah transaksi detail", ubah_transaksi_detail),
        "4" : ("Hapus transaksi detail", hapus_transaksi_detail)
    })
