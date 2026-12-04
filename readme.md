# FinTrack

Aplikasi web sederhana untuk mencatat dan mengelola keuangan pribadi (pemasukan dan pengeluaran).
Dibuat sebagai proyek UAS mata kuliah **Pemrograman Terstruktur** menggunakan Python dan Flask.

## Fitur

- **Dashboard**: ringkasan total pemasukan, total pengeluaran, saldo, grafik perbandingan, dan transaksi terbaru.
- **Kelola transaksi**: tambah, edit, dan hapus transaksi.
- **Pencarian (Linear Search)**: cari berdasarkan keterangan atau kategori.
- **Pengurutan (Bubble Sort)**: urutkan berdasarkan tanggal atau jumlah, naik atau turun.
- **Penyimpanan permanen**: data disimpan di file CSV sehingga tidak hilang saat aplikasi ditutup.
- **Validasi input**: jumlah harus lebih dari nol, semua field wajib diisi, dan pengeluaran tidak boleh melebihi saldo.

## Struktur Proyek

| File / Folder | Fungsi |
|---|---|
| `app.py` | Aplikasi Flask: routing dan penghubung antarmuka dengan logika data |
| `models.py` | Class `Transaksi` dan `ManajemenTransaksi` |
| `validasi.py` | Fungsi validasi input (memakai `raise`) |
| `storage.py` | Baca dan tulis file CSV (`with open()`, `try/except`) |
| `algoritma.py` | Algoritma Linear Search dan Bubble Sort |
| `test_service.py` | Unit test (`unittest`) |
| `templates/` | Halaman HTML (dashboard dan transaksi) |
| `static/` | File CSS |
| `data/transaksi.csv` | Data transaksi |

## Format Data

File `data/transaksi.csv` memiliki kolom berikut:

| Kolom | Keterangan |
|---|---|
| `id` | Nomor unik transaksi |
| `tanggal` | Tanggal transaksi (format `YYYY-MM-DD`) |
| `keterangan` | Deskripsi singkat transaksi |
| `kategori` | Kategori transaksi |
| `jenis` | `Pemasukan` atau `Pengeluaran` |
| `jumlah` | Nominal dalam rupiah (bilangan bulat) |

## Cara Menjalankan

1. Pastikan Python 3 sudah terpasang.
2. Pasang library yang dibutuhkan:

   ```
   pip install -r requirements.txt
   ```

3. Jalankan aplikasi:

   ```
   python app.py atau py app.py
   ```

4. Buka browser dan akses `http://127.0.0.1:5000`.

## Menjalankan Unit Test

```
python test_service.py
```

Atau dengan detail setiap tes:

```
python -m unittest -v test_service
```