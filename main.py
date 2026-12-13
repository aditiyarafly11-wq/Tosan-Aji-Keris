"""
main.py - gerbang masuk program "Tosan Aji Keris: Sistem Katalog dan Transaksi".
Tugas Besar Pemrograman Dasar 2026 - Rafli, Reffal, Fauzi (D3 TI 1D).
Jalankan dengan:  python main.py
"""
from penyimpanan import DATA, muat_semua
from menu_utama import jalankan_menu_utama


def tampilkan_pemberitahuan(daftar_pesan: list[str]) -> None:
    # prosedur: hanya mencetak, tidak mengembalikan nilai
    for pesan in daftar_pesan:
        print(f"[INFO] {pesan}")


def tampilkan_ringkasan() -> None:
    print(f"Data dimuat dari {len(DATA)} file JSON (folder data/):")
    for nama, tabel in DATA.items():
        print(f"  - {nama}.json : {len(tabel)} baris")


def jalankan_program() -> None:
    print("=" * 36)
    print("  TOSAN AJI KERIS")
    print("  Sistem Katalog dan Transaksi")
    print("=" * 36)
    tampilkan_pemberitahuan(muat_semua())
    tampilkan_ringkasan()
    try:
        jalankan_menu_utama()
    except (EOFError, KeyboardInterrupt):
        print("\nInput dihentikan, program ditutup dengan aman.")
    print("Terima kasih. Data sudah tersimpan di folder data/.")


if __name__ == "__main__":
    jalankan_program()
