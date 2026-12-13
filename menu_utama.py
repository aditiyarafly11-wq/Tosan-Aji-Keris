"""
menu_utama.py - menu utama: 9 modul dibagi Rafli (1-3), Reffal (4-6), Fauzi (7-9).
Setiap pilihan memanggil menu_* milik file view modul terkait.
"""
from menu import jalankan_menu
from kategori.view import menu_kategori
from produk.view import menu_produk
from metode_pembayaran.view import menu_metode_pembayaran
from kategori_penyerahan.view import menu_kategori_penyerahan
from kategori_persentase.view import menu_kategori_persentase
from persentase_penyerahan.view import menu_persentase_penyerahan
from user.view import menu_user
from transaksi.view import menu_transaksi
from transaksi_detail.view import menu_transaksi_detail


def jalankan_menu_utama() -> None:
    jalankan_menu("Menu Utama", {
        "1" : ("Kelola kategori", menu_kategori),
        "2" : ("Kelola metode pembayaran", menu_metode_pembayaran),
        "3" : ("Kelola produk", menu_produk),
        "4" : ("Kelola kategori penyerahan", menu_kategori_penyerahan),
        "5" : ("Kelola kategori persentase", menu_kategori_persentase),
        "6" : ("Kelola persentase penyerahan", menu_persentase_penyerahan),
        "7" : ("Kelola user", menu_user),
        "8" : ("Kelola transaksi", menu_transaksi),
        "9" : ("Kelola transaksi detail", menu_transaksi_detail)
    }, "Keluar")
