"""
kategori/view.py - tampilan & input modul Kategori (tanpa logika data).
Penanggung jawab: Rafli
"""
from kategori import core
from menu import jalankan_menu
from utils import input_angka, input_teks, input_ya_tidak


def tampilkan_kategori() -> None:
    data = core.ambil_semua()
    print(f"\nDAFTAR KATEGORI: \n")
    print(f"{'ID':<3} | {'Nama Kategori':<20} | {'Pusaka?':^10}")
    print("-" * 40)
    if not data:
        print("Data kategori masih kosong.")
    else:
        for id_kategori, info in data.items():
            status : str = "Ya"
            if info["is_pusaka"] == False:
                status = "Tidak"
            print(f"{id_kategori:<3} | {info['nama_kategori']:<20} | {status:^10}")


def tambah_kategori() -> None:
    nama : str = input_teks("Nama kategori")
    pusaka : bool = input_ya_tidak("Termasuk pusaka?")
    id_baru : int = core.tambah(nama, pusaka)
    print(f"Kategori berhasil ditambahkan dengan ID {id_baru}.")


def ubah_kategori() -> None:
    id_kategori : int = input_angka("ID kategori yang diubah")
    lama = core.ambil(id_kategori)
    nama : str = input_teks("Nama kategori", lama["nama_kategori"])
    pusaka : bool = input_ya_tidak("Termasuk pusaka?", lama["is_pusaka"])
    core.ubah(id_kategori, nama, pusaka)
    print("Kategori berhasil diubah.")


def hapus_kategori() -> None:
    id_kategori : int = input_angka("ID kategori yang dihapus")
    info = core.ambil(id_kategori)
    if input_ya_tidak(f"Yakin menghapus '{info['nama_kategori']}'?"):
        core.hapus(id_kategori)
        print("Kategori berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def menu_kategori() -> None:
    jalankan_menu("Kelola Kategori", {
        "1" : ("Tampilkan kategori", tampilkan_kategori),
        "2" : ("Tambah kategori", tambah_kategori),
        "3" : ("Ubah kategori", ubah_kategori),
        "4" : ("Hapus kategori", hapus_kategori)
    })
