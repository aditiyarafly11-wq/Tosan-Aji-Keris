"""
kategori_persentase/core.py - logika data Kategori Persentase (tanpa print/input).
Kolom rumus nilai_efektif tidak disimpan, dihitung oleh hitung_nilai_efektif().
Penanggung jawab: Reffal
"""
from penyimpanan import DATA, id_baru, simpan
from galat import DataTidakValid, cek_ada, cek_tidak_dipakai

TABEL : str = "kategori_persentase"
ACUAN : list[tuple[str, str]] = [("persentase_penyerahan", "id_persentase")]
JENIS : list[str] = ["Penambahan", "Pengurangan"]


def ambil_semua() -> dict[int, dict[str, str | float]]:
    return DATA[TABEL]


def ambil(id_persentase: int) -> dict[str, str | float]:
    return cek_ada(TABEL, id_persentase)


def hitung_nilai_efektif(id_persentase: int) -> float:
    # nilai_efektif = nilai_persen x (+1 jika Penambahan, -1 jika Pengurangan)
    info = ambil(id_persentase)
    if info["jenis"] == "Penambahan":
        return info["nilai_persen"]
    return -info["nilai_persen"]


def validasi(nama: str, jenis: str, nilai_persen: float) -> None:
    if not nama.strip():
        raise DataTidakValid("Nama persentase tidak boleh kosong.")
    if jenis not in JENIS:
        raise DataTidakValid("Jenis harus Penambahan atau Pengurangan.")
    if not 0 < nilai_persen <= 1:
        raise DataTidakValid("Nilai persen harus di antara 0% dan 100%.")


def tambah(nama: str, jenis: str, nilai_persen: float) -> int:
    validasi(nama, jenis, nilai_persen)
    id_persentase : int = id_baru(TABEL)
    DATA[TABEL][id_persentase] = {
        "nama_persentase" : nama.strip(), "jenis" : jenis, "nilai_persen" : nilai_persen
    }
    simpan(TABEL)
    return id_persentase


def ubah(id_persentase: int, nama: str, jenis: str, nilai_persen: float) -> None:
    info = ambil(id_persentase)
    validasi(nama, jenis, nilai_persen)
    info.update({"nama_persentase" : nama.strip(), "jenis" : jenis, "nilai_persen" : nilai_persen})
    simpan(TABEL)


def hapus(id_persentase: int) -> None:
    ambil(id_persentase)
    cek_tidak_dipakai(id_persentase, ACUAN)
    del DATA[TABEL][id_persentase]
    simpan(TABEL)
