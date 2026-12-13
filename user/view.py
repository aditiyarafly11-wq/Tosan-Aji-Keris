"""
user/view.py - tampilan & input modul User (tanpa logika data).
Penanggung jawab: Fauzi
"""
from user import core
from menu import jalankan_menu
from utils import input_angka, input_teks, input_ya_tidak


def tampilkan_user() -> None:
    data = core.ambil_semua()
    print(f"\nDAFTAR USER: \n")
    print(f"{'ID':<3} | {'Nama Lengkap':<22} | {'Username':<10} | {'Role':<18} | {'No HP':<14}")
    print("-" * 79)
    if not data:
        print("Data user masih kosong.")
    else:
        for id_user, info in data.items():
            print(f"{id_user:<3} | {info['nama_lengkap']:<22} | {info['username']:<10} | {info['role']:<18} | {info['no_hp']:<14}")


def isi_form_user(lama: dict | None = None) -> dict[str, str]:
    d : dict = lama or {}
    return {
        "nama_lengkap" : input_teks("Nama lengkap", d.get("nama_lengkap")),
        "username" : input_teks("Username", d.get("username")),
        "role" : input_teks("Role", d.get("role")),
        "no_hp" : input_teks("No HP", d.get("no_hp"))
    }


def tambah_user() -> None:
    id_baru : int = core.tambah(isi_form_user())
    print(f"User berhasil ditambahkan dengan ID {id_baru}.")


def ubah_user() -> None:
    id_user : int = input_angka("ID user yang diubah")
    core.ubah(id_user, isi_form_user(core.ambil(id_user)))
    print("User berhasil diubah.")


def hapus_user() -> None:
    id_user : int = input_angka("ID user yang dihapus")
    info = core.ambil(id_user)
    if input_ya_tidak(f"Yakin menghapus user '{info['username']}'?"):
        core.hapus(id_user)
        print("User berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def menu_user() -> None:
    jalankan_menu("Kelola User", {
        "1" : ("Tampilkan user", tampilkan_user),
        "2" : ("Tambah user", tambah_user),
        "3" : ("Ubah user", ubah_user),
        "4" : ("Hapus user", hapus_user)
    })
