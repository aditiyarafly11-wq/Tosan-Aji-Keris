"""
persentase_penyerahan/core.py - logika data Persentase Penyerahan (tanpa print/input).
Menghitung persentase_total yang dipakai harga jual di Transaksi Detail.
Penanggung jawab: Reffal
"""
from penyimpanan import DATA, id_baru, simpan
from galat import DataTidakValid, cek_ada
from kategori_persentase.core import hitung_nilai_efektif as efektif_kategori

TABEL : str = "persentase_penyerahan"


def ambil_semua() -> dict[int, dict[str, int]]:
    return DATA[TABEL]


def ambil(id_pp: int) -> dict[str, int]:
    return cek_ada(TABEL, id_pp)


def hitung_nilai_efektif(id_pp: int) -> float:
    # kolom rumus: nilai_efektif milik kategori persentase yang ditunjuk baris ini
    return efektif_kategori(ambil(id_pp)["id_persentase"])


def hitung_persentase_total(id_penyerahan: int) -> float:
    # jumlah nilai_efektif semua baris yang id_penyerahan-nya sama
    total : float = 0.0
    for id_pp, info in DATA[TABEL].items():
        if info["id_penyerahan"] == id_penyerahan:
            total += hitung_nilai_efektif(id_pp)
    return round(total, 10)


def validasi(id_penyerahan: int, id_persentase: int, id_sendiri: int = 0) -> None:
    cek_ada("kategori_penyerahan", id_penyerahan)
    cek_ada("kategori_persentase", id_persentase)
    for id_lain, info in DATA[TABEL].items():
        if id_lain != id_sendiri and info["id_penyerahan"] == id_penyerahan and info["id_persentase"] == id_persentase:
            raise DataTidakValid(f"Pasangan ini sudah ada (ID {id_lain}).")


def tambah(id_penyerahan: int, id_persentase: int) -> int:
    validasi(id_penyerahan, id_persentase)
    id_pp : int = id_baru(TABEL)
    DATA[TABEL][id_pp] = {"id_penyerahan" : id_penyerahan, "id_persentase" : id_persentase}
    simpan(TABEL)
    return id_pp


def ubah(id_pp: int, id_penyerahan: int, id_persentase: int) -> None:
    info = ambil(id_pp)
    validasi(id_penyerahan, id_persentase, id_pp)
    info.update({"id_penyerahan" : id_penyerahan, "id_persentase" : id_persentase})
    simpan(TABEL)


def hapus(id_pp: int) -> None:
    ambil(id_pp)
    del DATA[TABEL][id_pp]
    simpan(TABEL)
