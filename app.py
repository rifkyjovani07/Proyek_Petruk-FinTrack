
from flask import Flask, render_template

app = Flask(__name__)

# Data transaksi sementara untuk tampilan awal
transaksi = [
    {
        "tanggal": "01-11-2026",
        "keterangan": "Uang Saku",
        "kategori": "Pemasukan",
        "jenis": "Masuk",
        "nominal": 1000000
    },
    {
        "tanggal": "02-11-2026",
        "keterangan": "Makan Siang",
        "kategori": "Makanan",
        "jenis": "Keluar",
        "nominal": 25000
    },
    {
        "tanggal": "03-11-2026",
        "keterangan": "Transportasi",
        "kategori": "Transportasi",
        "jenis": "Keluar",
        "nominal": 15000
    }
]

@app.route("/")
def dashboard():
    # Menghitung pemasukan dan pengeluaran
    total_pemasukan = sum(
        data["nominal"] for data in transaksi
        if data["jenis"] == "Masuk"
    )

    total_pengeluaran = sum(
        data["nominal"] for data in transaksi
        if data["jenis"] == "Keluar"
    )

    saldo = total_pemasukan - total_pengeluaran

    return render_template(
        "dashboard.html",
        transaksi=transaksi,
        pemasukan=total_pemasukan,
        pengeluaran=total_pengeluaran,
        saldo=saldo
    )


if __name__ == "__main__":
    app.run(debug=True)
