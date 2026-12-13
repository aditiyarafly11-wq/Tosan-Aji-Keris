"""
kategori_persentase/view.py - tampilan & input modul Kategori Persentase.
Penanggung jawab: Reffal
"""
from kategori_persentase import core
from menu import jalankan_menu
from utils import format_persen, input_angka, input_desimal, input_pilihan, input_teks, input_ya_tidak


def tampilkan_kategori_persentase() -> None:
    data = core.ambil_semua()
    print(f"\nDAFTAR KATEGORI PERSENTASE: \n")
    print(f"{'ID':<3} | {'Nama Persentase':<24} | {'Jenis':<12} | {'Nilai Persen':>12} | {'Nilai Efektif':>13}")
    print("-" * 76)
    if not data:
        print("Data kategori persentase masih kosong.")
    else:
        for id_persentase, info in data.items():
            efektif : float = core.hitung_nilai_efektif(id_persentase)
            print(f"{id_persentase:<3} | {info['nama_persentase']:<24} | {info['jenis']:<12} | {format_persen(info['nilai_persen']):>12} | {format_persen(efektif):>13}")


def isi_form(lama: dict | None = None) -> tuple[str, str, float]:
    d : dict = lama or {}
    nama : str = input_teks("Nama persentase", d.get("nama_persentase"))
    jenis : str = input_pilihan("Jenis", core.JENIS, d.get("jenis"))
    lama_persen = round(d["nilai_persen"] * 100, 6) if d else None
    persen : float = input_desimal("Nilai persen (%) , contoh 2 atau 0.5", lama_persen)
    return nama, jenis, round(persen / 100, 6)


def tambah_kategori_persentase() -> None:
    id_baru : int = core.tambah(*isi_form())
    print(f"Kategori persentase berhasil ditambahkan dengan ID {id_baru}.")


def ubah_kategori_persentase() -> None:
    id_persentase : int = input_angka("ID persentase yang diubah")
    core.ubah(id_persentase, *isi_form(core.ambil(id_persentase)))
    print("Kategori persentase berhasil diubah.")


def hapus_kategori_persentase() -> None:
    id_persentase : int = input_angka("ID persentase yang dihapus")
    info = core.ambil(id_persentase)
    if input_ya_tidak(f"Yakin menghapus '{info['nama_persentase']}'?"):
        core.hapus(id_persentase)
        print("Kategori persentase berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def menu_kategori_persentase() -> None:
    jalankan_menu("Kelola Kategori Persentase", {
        "1" : ("Tampilkan kategori persentase", tampilkan_kategori_persentase),
        "2" : ("Tambah kategori persentase", tambah_kategori_persentase),
        "3" : ("Ubah kategori persentase", ubah_kategori_persentase),
        "4" : ("Hapus kategori persentase", hapus_kategori_persentase)
    })
