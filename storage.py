
import csv
import os

FOLDER_PROYEK = os.path.dirname(os.path.abspath(__file__))
LOKASI_FILE = os.path.join(FOLDER_PROYEK, "data", "transaksi.csv")

KOLOM = [
    "id",
    "tanggal",
    "keterangan",
    "kategori",
    "jenis",
    "jumlah"
]


def siapkan_file():
    """Membuat folder dan file CSV jika belum tersedia."""

    os.makedirs(os.path.dirname(LOKASI_FILE), exist_ok=True)

    if not os.path.exists(LOKASI_FILE) or os.path.getsize(LOKASI_FILE) == 0:
        with open(LOKASI_FILE, "w", newline="", encoding="utf-8") as file:
            penulis = csv.DictWriter(file, fieldnames=KOLOM)
            penulis.writeheader()


def baca_transaksi():
    """Membaca seluruh transaksi dari CSV."""

    siapkan_file()
    transaksi = []

    with open(LOKASI_FILE, "r", newline="", encoding="utf-8-sig") as file:
        pembaca = csv.DictReader(file)

        if pembaca.fieldnames is None:
            return transaksi

        pembaca.fieldnames = [
            kolom.strip() for kolom in pembaca.fieldnames
        ]

        if pembaca.fieldnames != KOLOM:
            raise ValueError("Header CSV tidak sesuai.")

        for baris in pembaca:
            baris["jumlah"] = int(baris["jumlah"])
            transaksi.append(baris)

    return transaksi


def tambah_transaksi(data):
    """Menambahkan transaksi baru ke CSV."""

    transaksi = baca_transaksi()
    transaksi.append(data)

    simpan_semua(transaksi)


def simpan_semua(transaksi):
    """Menyimpan ulang seluruh transaksi ke CSV."""

    siapkan_file()

    with open(LOKASI_FILE, "w", newline="", encoding="utf-8") as file:
        penulis = csv.DictWriter(file, fieldnames=KOLOM)
        penulis.writeheader()
        penulis.writerows(transaksi)
