"""
utils.py - helper tampilan & input yang dipakai semua file view.
Semua input dibungkus try/except ValueError + perulangan: input salah = diminta ulang.
"""


def format_rupiah(angka: int) -> str:
    return "Rp " + f"{angka:,}".replace(",", ".")


def format_persen(nilai: float) -> str:
    return f"{nilai * 100:.1f}%"


def _prompt(pesan: str, lama: object = None) -> str:
    if lama is None:
        return f"{pesan}: "
    tampil = ("Ya" if lama else "Tidak") if isinstance(lama, bool) else lama
    return f"{pesan} [{tampil}] (Enter = tetap): "


def input_teks(pesan: str, lama: str | None = None, opsional: bool = False) -> str | None:
    while True:
        jawaban : str = input(_prompt(pesan, lama)).strip()
        if jawaban == "" and lama is not None:
            return lama
        if opsional and jawaban in ("", "-"):
            return None
        if jawaban:
            return jawaban
        print("Input tidak valid! Tidak boleh kosong.")


def input_angka(pesan: str, lama: int | None = None, opsional: bool = False) -> int | None:
    while True:
        jawaban : str = input(_prompt(pesan, lama)).strip()
        if jawaban == "" and lama is not None:
            return lama
        if opsional and jawaban in ("", "-"):
            return None
        try:
            return int(jawaban)
        except ValueError:
            print("Input tidak valid! Harap masukkan angka bulat.")


def input_desimal(pesan: str, lama: float | None = None) -> float:
    while True:
        jawaban : str = input(_prompt(pesan, lama)).strip().replace(",", ".")
        if jawaban == "" and lama is not None:
            return lama
        try:
            return float(jawaban)
        except ValueError:
            print("Input tidak valid! Harap masukkan angka (contoh 2 atau 0.5).")


def input_ya_tidak(pesan: str, lama: bool | None = None) -> bool:
    while True:
        jawaban : str = input(_prompt(pesan + " (y/n)", lama)).strip().lower()
        if jawaban == "" and lama is not None:
            return lama
        if jawaban == "y":
            return True
        elif jawaban == "n":
            return False
        print("Input tidak valid! Harap ketik 'y' untuk Ya atau 'n' untuk Tidak.")


def input_pilihan(pesan: str, pilihan: list[str], lama: str | None = None) -> str:
    while True:
        jawaban : str = input(_prompt(f"{pesan} ({'/'.join(pilihan)})", lama)).strip()
        if jawaban == "" and lama is not None:
            return lama
        for kandidat in pilihan:
            if jawaban.lower() == kandidat.lower():
                return kandidat
        print(f"Input tidak valid! Pilih salah satu: {', '.join(pilihan)}.")
