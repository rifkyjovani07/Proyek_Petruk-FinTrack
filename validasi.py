"""Modul validasi: pemeriksaan input pengguna (memakai raise)."""


def validasi_jumlah(jumlah):
    """Memastikan jumlah transaksi lebih dari nol."""

    if jumlah <= 0:
        raise ValueError("Jumlah harus lebih dari nol!")