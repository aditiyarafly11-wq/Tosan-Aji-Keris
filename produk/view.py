"""
produk/view.py - tampilan & input modul Produk (tanpa logika data).
Penanggung jawab: Rafli
"""
from produk import core
from menu import jalankan_menu
from utils import format_rupiah, input_angka, input_teks, input_ya_tidak


def tampilkan_produk() -> None:
    data = core.ambil_semua()
    print(f"\nDAFTAR PRODUK: \n")
    print(f"{'ID':<3} | {'Kat':<3} | {'Nama Produk':<50} | {'Harga Dasar':>13} | {'Kode':<7} | {'Stok':^4} | {'Aktif?':^6}")
    print("-" * 106)
    if not data:
        print("Data produk masih kosong.")
    else:
        for id_produk, info in data.items():
            aktif : str = "Ya" if info["active"] else "Tidak"
            dhapur : str = "-"
            if info["dhapur"] is not None:
                dhapur = f"{info['dhapur']} ({info['jumlah_luk']} luk)"
            print(f"{id_produk:<3} | {info['id_kategori']:<3} | {info['nama_produk']:<50} | {format_rupiah(info['harga_dasar']):>13} | {info['kode_katalog']:<7} | {info['stok']:^4} | {aktif:^6}")
            print(f"      Dhapur: {dhapur} | Pamor: {info['pamor'] or '-'} | Tangguh: {info['tangguh'] or '-'}")
            print(f"      Deskripsi: {info['deskripsi']}")


def isi_form_produk(lama: dict | None = None) -> dict:
    d : dict = lama or {}   # lama = None saat tambah, berisi data lama saat ubah
    return {
        "id_kategori" : input_angka("ID kategori", d.get("id_kategori")),
        "nama_produk" : input_teks("Nama produk", d.get("nama_produk")),
        "deskripsi" : input_teks("Deskripsi", d.get("deskripsi")),
        "harga_dasar" : input_angka("Harga dasar (Rp)", d.get("harga_dasar")),
        "dhapur" : input_teks("Dhapur ('-' = kosong)", d.get("dhapur"), opsional=True),
        "jumlah_luk" : input_angka("Jumlah luk ('-' = kosong)", d.get("jumlah_luk"), opsional=True),
        "pamor" : input_teks("Pamor ('-' = kosong)", d.get("pamor"), opsional=True),
        "tangguh" : input_teks("Tangguh ('-' = kosong)", d.get("tangguh"), opsional=True),
        "kode_katalog" : input_teks("Kode katalog", d.get("kode_katalog")),
        "stok" : input_angka("Stok", d.get("stok")),
        "active" : input_ya_tidak("Produk aktif?", d.get("active"))
    }


def tambah_produk() -> None:
    id_baru : int = core.tambah(isi_form_produk())
    print(f"Produk berhasil ditambahkan dengan ID {id_baru}.")


def ubah_produk() -> None:
    id_produk : int = input_angka("ID produk yang diubah")
    core.ubah(id_produk, isi_form_produk(core.ambil(id_produk)))
    print("Produk berhasil diubah.")


def hapus_produk() -> None:
    id_produk : int = input_angka("ID produk yang dihapus")
    info = core.ambil(id_produk)
    if input_ya_tidak(f"Yakin menghapus '{info['nama_produk']}'?"):
        core.hapus(id_produk)
        print("Produk berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def menu_produk() -> None:
    jalankan_menu("Kelola Produk", {
        "1" : ("Tampilkan produk", tampilkan_produk),
        "2" : ("Tambah produk", tambah_produk),
        "3" : ("Ubah produk", ubah_produk),
        "4" : ("Hapus produk", hapus_produk)
    })
