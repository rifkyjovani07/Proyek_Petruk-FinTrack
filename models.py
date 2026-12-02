class Transaksi:
    """
    Class untuk menyimpan informasi transaksi keuangan.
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
        """
        Mengubah objek transaksi menjadi dictionary.
        """

        return {
            "id": self.id_transaksi,
            "tanggal": self.tanggal,
            "keterangan": self.keterangan,
            "kategori": self.kategori,
            "jenis": self.jenis,
            "jumlah": self.jumlah
        }
