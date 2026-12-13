"""
menu.py - satu prosedur menu generik yang dipakai menu utama dan menu tiap modul.
Di sinilah semua GalatAplikasi dari core ditangkap, jadi program tidak berhenti.
"""
from typing import Callable
from galat import GalatAplikasi


def jalankan_menu(judul: str, aksi: dict[str, tuple[str, Callable[[], None]]], teks_keluar: str = "Kembali") -> None:
    while True:
        print("\n" + "=" * 54 + "\n" + "PROGRAM PENGELOLAAN TOSAN AJI KERIS".center(54) + "\n" + "=" * 54)
        print(judul.upper().center(54) + "\n")
        for nomor, (nama, _) in aksi.items():
            print(f"  {nomor}. {nama}")
        print(f"\n  0. {teks_keluar}\n" + "-" * 54)
        pilihan : str = input("Masukkan pilihan Anda: ").strip()
        if pilihan == "0":
            break
        elif pilihan in aksi:
            try:
                aksi[pilihan][1]()
            except GalatAplikasi as galat:
                print(f"Gagal: {galat}")
            except OSError as galat:
                print(f"Gagal mengakses file: {galat}")
        else:
            print("Pilihan tidak tersedia, coba lagi.")
