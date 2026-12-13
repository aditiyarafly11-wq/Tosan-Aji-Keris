"""
kategori_penyerahan/view.py - tampilan & input modul Kategori Penyerahan.
Penanggung jawab: Reffal
"""
from kategori_penyerahan import core
from menu import jalankan_menu
from utils import input_angka, input_teks, input_ya_tidak


def tampilkan_kategori_penyerahan() -> None:
    data = core.ambil_semua()
    print(f"\nDAFTAR KATEGORI PENYERAHAN: \n")
    print(f"{'ID':<3} | {'Nama Penyerahan':<20}")
    print("-" * 30)
    if not data:
        print("Data kategori penyerahan masih kosong.")
    else:
        for id_penyerahan, info in data.items():
            print(f"{id_penyerahan:<3} | {info['nama_penyerahan']:<20}")


def tambah_kategori_penyerahan() -> None:
    nama : str = input_teks("Nama penyerahan")
    id_baru : int = core.tambah(nama)
    print(f"Kategori penyerahan berhasil ditambahkan dengan ID {id_baru}.")


def ubah_kategori_penyerahan() -> None:
    id_penyerahan : int = input_angka("ID penyerahan yang diubah")
    lama = core.ambil(id_penyerahan)
    nama : str = input_teks("Nama penyerahan", lama["nama_penyerahan"])
    core.ubah(id_penyerahan, nama)
    print("Kategori penyerahan berhasil diubah.")


def hapus_kategori_penyerahan() -> None:
    id_penyerahan : int = input_angka("ID penyerahan yang dihapus")
    info = core.ambil(id_penyerahan)
    if input_ya_tidak(f"Yakin menghapus '{info['nama_penyerahan']}'?"):
        core.hapus(id_penyerahan)
        print("Kategori penyerahan berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def menu_kategori_penyerahan() -> None:
    jalankan_menu("Kelola Kategori Penyerahan", {
        "1" : ("Tampilkan kategori penyerahan", tampilkan_kategori_penyerahan),
        "2" : ("Tambah kategori penyerahan", tambah_kategori_penyerahan),
        "3" : ("Ubah kategori penyerahan", ubah_kategori_penyerahan),
        "4" : ("Hapus kategori penyerahan", hapus_kategori_penyerahan)
    })
