"""
transaksi/view.py - tampilan & input modul Transaksi (tanpa logika data).
Penanggung jawab: Fauzi
"""
from datetime import date
from transaksi import core
from transaksi_detail.view import tambah_transaksi_detail
from galat import GalatAplikasi
from menu import jalankan_menu
from utils import format_rupiah, input_angka, input_teks, input_ya_tidak


def tampilkan_transaksi() -> None:
    data = core.ambil_semua()
    print(f"\nDAFTAR TRANSAKSI: \n")
    print(f"{'ID':<3} | {'User':^4} | {'Serah':^5} | {'Metode':^6} | {'Pelanggan':<16} | {'Kota':<10} | {'Tanggal':^10} | {'Total':>14} | {'Status':<8}")
    print("-" * 100)
    if not data:
        print("Data transaksi masih kosong.")
    else:
        for id_transaksi, info in data.items():
            total : int = core.hitung_total(id_transaksi)
            print(f"{id_transaksi:<3} | {info['id_user']:^4} | {info['id_penyerahan']:^5} | {info['id_metode']:^6} | {info['nama_pelanggan']:<16} | {info['kota_pelanggan']:<10} | {info['tanggal']:^10} | {format_rupiah(total):>14} | {info['status']:<8}")


def isi_form_transaksi(lama: dict | None = None) -> dict:
    d : dict = lama or {}
    return {
        "id_user" : input_angka("ID user (kasir)", d.get("id_user")),
        "id_penyerahan" : input_angka("ID penyerahan", d.get("id_penyerahan")),
        "id_metode" : input_angka("ID metode pembayaran", d.get("id_metode")),
        "nama_pelanggan" : input_teks("Nama pelanggan", d.get("nama_pelanggan")),
        "kota_pelanggan" : input_teks("Kota pelanggan", d.get("kota_pelanggan")),
        "tanggal" : input_teks("Tanggal (YYYY-MM-DD)", d.get("tanggal") or date.today().isoformat()),
        "status" : input_teks("Status (mis. Dikirim/Selesai/Lunas)", d.get("status"))
    }


def tambah_transaksi() -> None:
    id_transaksi : int = core.tambah(isi_form_transaksi())
    print(f"Transaksi berhasil dibuat dengan ID {id_transaksi}.")
    while input_ya_tidak("Tambah item produk ke transaksi ini?"):
        try:
            tambah_transaksi_detail(id_transaksi)
        except GalatAplikasi as galat:
            print(f"Gagal: {galat}")
    print(f"Total transaksi: {format_rupiah(core.hitung_total(id_transaksi))}")


def ubah_transaksi() -> None:
    id_transaksi : int = input_angka("ID transaksi yang diubah")
    core.ubah(id_transaksi, isi_form_transaksi(core.ambil(id_transaksi)))
    print("Transaksi berhasil diubah.")


def hapus_transaksi() -> None:
    id_transaksi : int = input_angka("ID transaksi yang dihapus")
    info = core.ambil(id_transaksi)
    if input_ya_tidak(f"Yakin menghapus transaksi {info['nama_pelanggan']}?"):
        core.hapus(id_transaksi)
        print("Transaksi berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def menu_transaksi() -> None:
    jalankan_menu("Kelola Transaksi", {
        "1" : ("Tampilkan transaksi", tampilkan_transaksi),
        "2" : ("Tambah transaksi", tambah_transaksi),
        "3" : ("Ubah transaksi", ubah_transaksi),
        "4" : ("Hapus transaksi", hapus_transaksi)
    })
