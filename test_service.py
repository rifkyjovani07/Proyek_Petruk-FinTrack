import unittest

from algoritma import linear_search, bubble_sort
from models import Transaksi, ManajemenTransaksi


class TestFinTrack(unittest.TestCase):

    def setUp(self):
        """Menyiapkan data untuk pengujian."""

        self.data = [
            {
                "id": "1",
                "tanggal": "2026-12-01",
                "keterangan": "Beli Makan",
                "kategori": "Makanan",
                "jenis": "Pengeluaran",
                "jumlah": 15000
            },
            {
                "id": "2",
                "tanggal": "2026-12-02",
                "keterangan": "Uang Saku",
                "kategori": "Pemasukan",
                "jenis": "Pemasukan",
                "jumlah": 100000
            },
            {
                "id": "3",
                "tanggal": "2026-12-03",
                "keterangan": "Beli Buku",
                "kategori": "Pendidikan",
                "jenis": "Pengeluaran",
                "jumlah": 25000
            }
        ]

    def test_linear_search(self):
        hasil = linear_search(self.data, "makan")

        self.assertEqual(len(hasil), 1)

    def test_linear_search_tidak_ditemukan(self):
        hasil = linear_search(self.data, "Transportasi")

        self.assertEqual(len(hasil), 0)

    def test_bubble_sort_naik(self):
        hasil = bubble_sort(self.data, "jumlah", arah="naik")

        self.assertEqual(
            [item["jumlah"] for item in hasil],
            [15000, 25000, 100000]
        )

    def test_bubble_sort_turun(self):
        hasil = bubble_sort(self.data, "jumlah", arah="turun")

        self.assertEqual(
            [item["jumlah"] for item in hasil],
            [100000, 25000, 15000]
        )

    def test_transaksi(self):
        transaksi = Transaksi(
            "4",
            "2026-12-04",
            "Beli Pulpen",
            "Pendidikan",
            "Pengeluaran",
            5000
        )

        hasil = transaksi.ke_dictionary()

        self.assertEqual(hasil["keterangan"], "Beli Pulpen")

    def test_hitung_saldo(self):
        manajemen = ManajemenTransaksi(self.data)

        self.assertEqual(manajemen.hitung_saldo(), 60000)


if __name__ == "__main__":
    unittest.main()
