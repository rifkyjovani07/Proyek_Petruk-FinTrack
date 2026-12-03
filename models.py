class Transaksi:
    """
    Class untuk menyimpan informasi satu transaksi.
    """

    def __init__(self, id_transaksi, tanggal, keterangan,
                 kategori, jenis, jumlah):

        self.id_transaksi = id_transaksi
        self.tanggal = tanggal
        self.keterangan = keterangan
        self.kategori = kategori
        self.jenis = jenis
        self.jumlah = jumlah

    def ke_dictionary(self):
        """Mengubah objek transaksi menjadi dictionary."""

        return {
            "id": self.id_transaksi,
            "tanggal": self.tanggal,
            "keterangan": self.keterangan,
            "kategori": self.kategori,
            "jenis": self.jenis,
            "jumlah": self.jumlah
        }


class ManajemenTransaksi:
    """
    Class untuk mengelola kumpulan transaksi.
    """

    def __init__(self, daftar_transaksi):
        self.daftar_transaksi = daftar_transaksi

    def hitung_pemasukan(self):
        """Menghitung seluruh pemasukan."""

        return sum(
            int(item["jumlah"])
            for item in self.daftar_transaksi
            if item["jenis"] == "Pemasukan"
        )

    def hitung_pengeluaran(self):
        """Menghitung seluruh pengeluaran."""

        return sum(
            int(item["jumlah"])
            for item in self.daftar_transaksi
            if item["jenis"] == "Pengeluaran"
        )

    def hitung_saldo(self):
        """Menghitung saldo akhir."""

        return self.hitung_pemasukan() - self.hitung_pengeluaran()

def validasi_jumlah(jumlah):
    """Memastikan jumlah transaksi lebih dari nol."""

    if jumlah <= 0:
        raise ValueError("Jumlah harus lebih dari nol!")
