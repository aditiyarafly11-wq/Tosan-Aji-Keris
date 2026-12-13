"""
data_awal.py
Data awal (seed) dari Tosan_Aji_Keris_Data_v3.xlsx. Hanya kolom non-rumus.
Dipakai penyimpanan.py bila file JSON belum ada atau rusak.
Kolom rumus (nilai_efektif, total, harga_dasar/persentase_total/harga_jual/subtotal
pada transaksi_detail) TIDAK disimpan; dihitung oleh fungsi hitung_* di core.
"""

daftar_kategori : dict[ int, dict[str, str | bool] ] = {
    1 : {
        "nama_kategori" : "Keris",
        "is_pusaka" : True
    },
    2 : {
        "nama_kategori" : "Aksesoris Keris",
        "is_pusaka" : False
    }
}

daftar_produk : dict[ int, dict[str, int | str | bool | None] ] = {
    1 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Gumbeng Pajajaran Pamor Banyu Mili",
        "deskripsi" : "Dhapur lurus bentuk sederhana, bilah lebar",
        "harga_dasar" : 1800000,
        "dhapur" : "Gumbeng",
        "jumlah_luk" : 0,
        "pamor" : "Banyu Mili",
        "tangguh" : "Pajajaran",
        "kode_katalog" : "DN393",
        "stok" : 1,
        "active" : True
    },
    2 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Brojol Pamor Rojo Gundolo Tangguh Ngadiboyo",
        "deskripsi" : "Dhapur lurus sederhana, simbol permulaan",
        "harga_dasar" : 1650000,
        "dhapur" : "Brojol",
        "jumlah_luk" : 0,
        "pamor" : "Rojo Gundolo",
        "tangguh" : "Ngadiboyo",
        "kode_katalog" : "DN385",
        "stok" : 1,
        "active" : True
    },
    3 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Brojol Pamor Tritik Tangguh Madiun",
        "deskripsi" : "Pamor Tritik pola garis wengkon melengkung",
        "harga_dasar" : 3550000,
        "dhapur" : "Brojol",
        "jumlah_luk" : 0,
        "pamor" : "Tritik",
        "tangguh" : "Madiun",
        "kode_katalog" : "AQ379",
        "stok" : 1,
        "active" : True
    },
    4 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Jangkung Pacar Tangguh Madiun",
        "deskripsi" : "Dhapur luk 3, pamor kulit semangka",
        "harga_dasar" : 4500000,
        "dhapur" : "Jangkung Pacar",
        "jumlah_luk" : 3,
        "pamor" : "Ngulit Semangka",
        "tangguh" : "Madiun",
        "kode_katalog" : "F378",
        "stok" : 1,
        "active" : True
    },
    5 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Tilam Upih Pamor Tirto Tumetes Pajajaran",
        "deskripsi" : "Dhapur lurus, simbol ketenteraman rumah tangga",
        "harga_dasar" : 1550000,
        "dhapur" : "Tilam Upih",
        "jumlah_luk" : 0,
        "pamor" : "Tirto Tumetes",
        "tangguh" : "Pajajaran",
        "kode_katalog" : "TAG230",
        "stok" : 1,
        "active" : True
    },
    6 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Jalak Sangu Tumpeng Tangguh Tuban",
        "deskripsi" : "Dhapur lurus dengan ricikan khas",
        "harga_dasar" : 3500000,
        "dhapur" : "Jalak Sangu Tumpeng",
        "jumlah_luk" : 0,
        "pamor" : None,
        "tangguh" : "Tuban",
        "kode_katalog" : "F394",
        "stok" : 1,
        "active" : True
    },
    7 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Sabuk Inten Luk 11 Tangguh Cirebon",
        "deskripsi" : "Dhapur luk 11, tampilan anggun",
        "harga_dasar" : 6511000,
        "dhapur" : "Sabuk Inten",
        "jumlah_luk" : 11,
        "pamor" : None,
        "tangguh" : "Cirebon",
        "kode_katalog" : "FEN382",
        "stok" : 1,
        "active" : True
    },
    8 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Santan Luk 11 Mataram Senopaten",
        "deskripsi" : "Dhapur luk 11",
        "harga_dasar" : 3500000,
        "dhapur" : "Santan",
        "jumlah_luk" : 11,
        "pamor" : None,
        "tangguh" : "Mataram Senopaten",
        "kode_katalog" : "F227",
        "stok" : 1,
        "active" : True
    },
    9 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Pulanggeni Luk 5 Pamor Ngulit Semangka",
        "deskripsi" : "Dhapur luk 5, pamor kulit semangka",
        "harga_dasar" : 2555000,
        "dhapur" : "Pulanggeni",
        "jumlah_luk" : 5,
        "pamor" : "Ngulit Semangka",
        "tangguh" : None,
        "kode_katalog" : "TAG384",
        "stok" : 1,
        "active" : True
    },
    10 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Sempono Luk 9 Tinatah Emas Sepuh",
        "deskripsi" : "Dhapur luk 9, tinatah emas",
        "harga_dasar" : 3500000,
        "dhapur" : "Sempono",
        "jumlah_luk" : 9,
        "pamor" : None,
        "tangguh" : None,
        "kode_katalog" : "F391",
        "stok" : 1,
        "active" : True
    },
    11 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Jalak Ngoceh Pamor Wengkon Isen",
        "deskripsi" : "Dhapur lurus, pamor wengkon isen",
        "harga_dasar" : 2500000,
        "dhapur" : "Jalak Ngoceh",
        "jumlah_luk" : 0,
        "pamor" : "Wengkon Isen",
        "tangguh" : None,
        "kode_katalog" : "F390",
        "stok" : 1,
        "active" : True
    },
    12 : {
        "id_kategori" : 1,
        "nama_produk" : "Keris Carita Keprabon Luk 11 Mataram Senopaten",
        "deskripsi" : "Dhapur luk 11",
        "harga_dasar" : 5000000,
        "dhapur" : "Carita Keprabon",
        "jumlah_luk" : 11,
        "pamor" : None,
        "tangguh" : "Mataram Senopaten",
        "kode_katalog" : "PNJ244",
        "stok" : 1,
        "active" : True
    },
    13 : {
        "id_kategori" : 2,
        "nama_produk" : "Pendok Bunton Kuningan Suasa",
        "deskripsi" : "Pelindung gandar warangka, model bunton",
        "harga_dasar" : 315000,
        "dhapur" : None,
        "jumlah_luk" : None,
        "pamor" : None,
        "tangguh" : None,
        "kode_katalog" : "KA018",
        "stok" : 1,
        "active" : True
    },
    14 : {
        "id_kategori" : 2,
        "nama_produk" : "Pendok Slorok Kemalo Merah Abrit",
        "deskripsi" : "Pendok slorok, warna kemalo merah",
        "harga_dasar" : 275000,
        "dhapur" : None,
        "jumlah_luk" : None,
        "pamor" : None,
        "tangguh" : None,
        "kode_katalog" : "KA017",
        "stok" : 1,
        "active" : True
    },
    15 : {
        "id_kategori" : 2,
        "nama_produk" : "Pendok Slorok Jogja Kemalo Hitam",
        "deskripsi" : "Pendok slorok gaya Yogyakarta",
        "harga_dasar" : 275000,
        "dhapur" : None,
        "jumlah_luk" : None,
        "pamor" : None,
        "tangguh" : None,
        "kode_katalog" : "KA016",
        "stok" : 1,
        "active" : True
    },
    16 : {
        "id_kategori" : 2,
        "nama_produk" : "Pendok Bunton Sepuh Perak",
        "deskripsi" : "Pendok bunton warna perak",
        "harga_dasar" : 280000,
        "dhapur" : None,
        "jumlah_luk" : None,
        "pamor" : None,
        "tangguh" : None,
        "kode_katalog" : "KA015",
        "stok" : 1,
        "active" : True
    }
}

daftar_kategori_penyerahan : dict[ int, dict[str, str] ] = {
    1 : {
        "nama_penyerahan" : "Ambil di Galeri"
    },
    2 : {
        "nama_penyerahan" : "Dikirim Ekspedisi"
    }
}

daftar_kategori_persentase : dict[ int, dict[str, str | float] ] = {
    1 : {
        "nama_persentase" : "Biaya Admin Galeri",
        "jenis" : "Penambahan",
        "nilai_persen" : 0.02
    },
    2 : {
        "nama_persentase" : "Asuransi Pengiriman",
        "jenis" : "Penambahan",
        "nilai_persen" : 0.005
    },
    3 : {
        "nama_persentase" : "Diskon Ambil Langsung",
        "jenis" : "Pengurangan",
        "nilai_persen" : 0.05
    }
}

daftar_persentase_penyerahan : dict[ int, dict[str, int] ] = {
    1 : {
        "id_penyerahan" : 1,
        "id_persentase" : 1
    },
    2 : {
        "id_penyerahan" : 1,
        "id_persentase" : 3
    },
    3 : {
        "id_penyerahan" : 2,
        "id_persentase" : 1
    },
    4 : {
        "id_penyerahan" : 2,
        "id_persentase" : 2
    }
}

daftar_metode_pembayaran : dict[ int, dict[str, str | bool] ] = {
    1 : {
        "nama_metode" : "Transfer Bank",
        "aktif" : True
    },
    2 : {
        "nama_metode" : "QRIS",
        "aktif" : True
    },
    3 : {
        "nama_metode" : "Tunai",
        "aktif" : True
    }
}

daftar_user : dict[ int, dict[str, str] ] = {
    1 : {
        "nama_lengkap" : "Rafli Aditya Wardana",
        "username" : "rafli",
        "role" : "Pemilik Galeri",
        "no_hp" : "081234569001"
    },
    2 : {
        "nama_lengkap" : "Reffal",
        "username" : "reffal",
        "role" : "Pengelola Koleksi",
        "no_hp" : "081234569002"
    },
    3 : {
        "nama_lengkap" : "Fauzi",
        "username" : "fauzi",
        "role" : "Kasir",
        "no_hp" : "081234569003"
    }
}

daftar_transaksi : dict[ int, dict[str, int | str] ] = {
    1 : {
        "id_user" : 3,
        "id_penyerahan" : 2,
        "id_metode" : 1,
        "nama_pelanggan" : "Budi Santoso",
        "kota_pelanggan" : "Indramayu",
        "tanggal" : "2026-11-02",
        "status" : "Selesai"
    },
    2 : {
        "id_user" : 3,
        "id_penyerahan" : 1,
        "id_metode" : 3,
        "nama_pelanggan" : "Siti Rahmawati",
        "kota_pelanggan" : "Cirebon",
        "tanggal" : "2026-11-05",
        "status" : "Selesai"
    },
    3 : {
        "id_user" : 3,
        "id_penyerahan" : 2,
        "id_metode" : 2,
        "nama_pelanggan" : "Ahmad Fauzan",
        "kota_pelanggan" : "Bandung",
        "tanggal" : "2026-11-09",
        "status" : "Dikirim"
    },
    4 : {
        "id_user" : 3,
        "id_penyerahan" : 2,
        "id_metode" : 1,
        "nama_pelanggan" : "Dewi Lestari",
        "kota_pelanggan" : "Jakarta",
        "tanggal" : "2026-11-12",
        "status" : "Lunas"
    }
}

daftar_transaksi_detail : dict[ int, dict[str, int] ] = {
    1 : {
        "id_transaksi" : 1,
        "id_produk" : 2,
        "jumlah" : 1
    },
    2 : {
        "id_transaksi" : 1,
        "id_produk" : 13,
        "jumlah" : 1
    },
    3 : {
        "id_transaksi" : 2,
        "id_produk" : 6,
        "jumlah" : 1
    },
    4 : {
        "id_transaksi" : 3,
        "id_produk" : 5,
        "jumlah" : 1
    },
    5 : {
        "id_transaksi" : 3,
        "id_produk" : 16,
        "jumlah" : 1
    },
    6 : {
        "id_transaksi" : 4,
        "id_produk" : 3,
        "jumlah" : 1
    }
}

DATA_AWAL : dict[str, dict[int, dict]] = {
    "kategori" : daftar_kategori,
    "produk" : daftar_produk,
    "kategori_penyerahan" : daftar_kategori_penyerahan,
    "kategori_persentase" : daftar_kategori_persentase,
    "persentase_penyerahan" : daftar_persentase_penyerahan,
    "metode_pembayaran" : daftar_metode_pembayaran,
    "user" : daftar_user,
    "transaksi" : daftar_transaksi,
    "transaksi_detail" : daftar_transaksi_detail
}
