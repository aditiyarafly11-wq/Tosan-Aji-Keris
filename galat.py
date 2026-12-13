"""
galat.py - kelas exception aplikasi + pemeriksaan relasi antar tabel.
Tanpa print/input: hanya melempar exception, ditangkap oleh menu.py (jalankan_menu) dan lapisan view.
"""
from penyimpanan import DATA


class GalatAplikasi(Exception):
    """Induk semua kesalahan yang sengaja dilempar oleh logika (core)."""


class DataTidakDitemukan(GalatAplikasi):
    """ID yang dicari tidak ada di tabel."""


class DataMasihDipakai(GalatAplikasi):
    """Data tidak boleh dihapus karena masih direferensikan tabel lain."""


class DataTidakValid(GalatAplikasi):
    """Isi data melanggar aturan (kosong, negatif, duplikat, dll)."""


class StokHabis(GalatAplikasi):
    """Stok produk tidak cukup / sudah 0."""


def cek_ada(tabel: str, id_data: int) -> dict:
    # mengembalikan baris data; melempar DataTidakDitemukan bila ID tidak ada
    if id_data not in DATA[tabel]:
        raise DataTidakDitemukan(f"ID {id_data} tidak ditemukan di tabel {tabel}.")
    return DATA[tabel][id_data]


def cek_tidak_dipakai(id_data: int, acuan: list[tuple[str, str]]) -> None:
    # acuan = daftar (tabel_lain, kolom_foreign_key) yang menunjuk ke data ini
    for tabel, kolom in acuan:
        for info in DATA[tabel].values():
            if info[kolom] == id_data:
                raise DataMasihDipakai(
                    f"Data masih dipakai tabel {tabel} (kolom {kolom}), hapus data itu dulu."
                )
