
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def dashboard():
    """
    Menampilkan dashboard utama FinTrack.
    """

    transaksi = [
        {
            "tanggal": "01-12-2026",
            "keterangan": "Uang saku",
            "kategori": "Pemasukan",
            "jenis": "Pemasukan",
            "jumlah": 500000
        },
        {
            "tanggal": "02-12-2026",
            "keterangan": "Makan siang",
            "kategori": "Makanan",
            "jenis": "Pengeluaran",
            "jumlah": 25000
        },
        {
            "tanggal": "02-12-2026",
            "keterangan": "Transportasi",
            "kategori": "Transportasi",
            "jenis": "Pengeluaran",
            "jumlah": 15000
        },
        {
            "tanggal": "03-12-2026",
            "keterangan": "Membeli buku",
            "kategori": "Pendidikan",
            "jenis": "Pengeluaran",
            "jumlah": 50000
        }
    ]

    total_pemasukan = 500000
    total_pengeluaran = 90000
    saldo = total_pemasukan - total_pengeluaran

    return render_template(
        "dashboard.html",
        transaksi=transaksi,
        total_pemasukan=total_pemasukan,
        total_pengeluaran=total_pengeluaran,
        saldo=saldo
    )


if __name__ == "__main__":
    app.run(debug=True)
