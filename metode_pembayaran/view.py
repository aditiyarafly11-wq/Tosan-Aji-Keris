"""
metode_pembayaran/view.py - tampilan & input modul Metode Pembayaran.
Penanggung jawab: Rafli
"""
from metode_pembayaran import core
from menu import jalankan_menu
from utils import input_angka, input_teks, input_ya_tidak


def tampilkan_metode_pembayaran() -> None:
    data = core.ambil_semua()
    print(f"\nDAFTAR METODE PEMBAYARAN: \n")
    print(f"{'ID':<3} | {'Nama Metode':<20} | {'Aktif?':^10}")
    print("-" * 40)
    if not data:
        print("Data metode pembayaran masih kosong.")
    else:
        for id_metode, info in data.items():
            status : str = "Ya"
            if info["aktif"] == False:
                status = "Tidak"
            print(f"{id_metode:<3} | {info['nama_metode']:<20} | {status:^10}")


def tambah_metode_pembayaran() -> None:
    nama : str = input_teks("Nama metode pembayaran")
    aktif : bool = input_ya_tidak("Metode aktif?")
    id_baru : int = core.tambah(nama, aktif)
    print(f"Metode pembayaran berhasil ditambahkan dengan ID {id_baru}.")


def ubah_metode_pembayaran() -> None:
    id_metode : int = input_angka("ID metode yang diubah")
    lama = core.ambil(id_metode)
    nama : str = input_teks("Nama metode pembayaran", lama["nama_metode"])
    aktif : bool = input_ya_tidak("Metode aktif?", lama["aktif"])
    core.ubah(id_metode, nama, aktif)
    print("Metode pembayaran berhasil diubah.")


def hapus_metode_pembayaran() -> None:
    id_metode : int = input_angka("ID metode yang dihapus")
    info = core.ambil(id_metode)
    if input_ya_tidak(f"Yakin menghapus '{info['nama_metode']}'?"):
        core.hapus(id_metode)
        print("Metode pembayaran berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def menu_metode_pembayaran() -> None:
    jalankan_menu("Kelola Metode Pembayaran", {
        "1" : ("Tampilkan metode pembayaran", tampilkan_metode_pembayaran),
        "2" : ("Tambah metode pembayaran", tambah_metode_pembayaran),
        "3" : ("Ubah metode pembayaran", ubah_metode_pembayaran),
        "4" : ("Hapus metode pembayaran", hapus_metode_pembayaran)
    })
