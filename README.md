# Tosan Aji Keris: Sistem Katalog dan Transaksi

Tugas Besar Pemrograman Dasar 2026 - D3 TI 1D, Politeknik Negeri Indramayu
Kelompok: Rafli (Kategori, Metode Pembayaran, Produk), Reffal (Kategori Penyerahan, Kategori Persentase,
Persentase Penyerahan), Fauzi (User, Transaksi, Transaksi Detail).

Aplikasi CLI Python (tanpa library tambahan). Jalankan: `python main.py`

- `<modul>/core.py`  : data & logika (tanpa print/input)
- `<modul>/view.py`  : tampilan & input (tanpa logika data)
- `penyimpanan.py`   : simpan/muat 9 file JSON di folder `data/` (key JSON string -> int saat dimuat)
- `data_awal.py`     : data awal dari `Tosan_Aji_Keris_Data_v3.xlsx` (dipakai bila file JSON hilang/rusak)
- `galat.py`, `utils.py`, `menu.py`, `menu_utama.py`, `main.py` : exception, helper input, menu, gerbang masuk
