"""
persentase_penyerahan/view.py - tampilan & input modul Persentase Penyerahan.
Penanggung jawab: Reffal
"""
from persentase_penyerahan import core
from menu import jalankan_menu
from utils import format_persen, input_angka, input_ya_tidak


def tampilkan_persentase_penyerahan() -> None:
    data = core.ambil_semua()
    print(f"\nDAFTAR PERSENTASE PENYERAHAN: \n")
    print(f"{'ID':<3} | {'ID Penyerahan':^13} | {'ID Persentase':^13} | {'Nilai Efektif':>13}")
    print("-" * 52)
    if not data:
        print("Data persentase penyerahan masih kosong.")
    else:
        for id_pp, info in data.items():
            efektif : float = core.hitung_nilai_efektif(id_pp)
            print(f"{id_pp:<3} | {info['id_penyerahan']:^13} | {info['id_persentase']:^13} | {format_persen(efektif):>13}")


def tambah_persentase_penyerahan() -> None:
    id_penyerahan : int = input_angka("ID penyerahan")
    id_persentase : int = input_angka("ID persentase")
    id_baru : int = core.tambah(id_penyerahan, id_persentase)
    print(f"Persentase penyerahan berhasil ditambahkan dengan ID {id_baru}.")


def ubah_persentase_penyerahan() -> None:
    id_pp : int = input_angka("ID yang diubah")
    lama = core.ambil(id_pp)
    id_penyerahan : int = input_angka("ID penyerahan", lama["id_penyerahan"])
    id_persentase : int = input_angka("ID persentase", lama["id_persentase"])
    core.ubah(id_pp, id_penyerahan, id_persentase)
    print("Persentase penyerahan berhasil diubah.")


def hapus_persentase_penyerahan() -> None:
    id_pp : int = input_angka("ID yang dihapus")
    core.ambil(id_pp)
    if input_ya_tidak(f"Yakin menghapus persentase penyerahan ID {id_pp}?"):
        core.hapus(id_pp)
        print("Persentase penyerahan berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def menu_persentase_penyerahan() -> None:
    jalankan_menu("Kelola Persentase Penyerahan", {
        "1" : ("Tampilkan persentase penyerahan", tampilkan_persentase_penyerahan),
        "2" : ("Tambah persentase penyerahan", tambah_persentase_penyerahan),
        "3" : ("Ubah persentase penyerahan", ubah_persentase_penyerahan),
        "4" : ("Hapus persentase penyerahan", hapus_persentase_penyerahan)
    })
