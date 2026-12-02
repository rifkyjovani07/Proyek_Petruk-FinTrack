
from flask import Flask, render_template, request, redirect, url_for
from models import Transaksi
from storage import baca_transaksi, tambah_transaksi, simpan_semua
from datetime import date

app = Flask(__name__)


@app.route("/")
def dashboard():
    """
    Menampilkan ringkasan keuangan dan transaksi terbaru.
    """

    transaksi = baca_transaksi()

    total_pemasukan = sum(
        int(item["jumlah"])
        for item in transaksi
        if item["jenis"] == "Pemasukan"
    )

    total_pengeluaran = sum(
        int(item["jumlah"])
        for item in transaksi
        if item["jenis"] == "Pengeluaran"
    )

    saldo = total_pemasukan - total_pengeluaran

    nilai_terbesar = max(total_pemasukan, total_pengeluaran, 1)

    lebar_pemasukan = total_pemasukan / nilai_terbesar * 100
    lebar_pengeluaran = total_pengeluaran / nilai_terbesar * 100

    return render_template(
        "dashboard.html",
        transaksi=transaksi[-5:][::-1],
        total_pemasukan=total_pemasukan,
        total_pengeluaran=total_pengeluaran,
        saldo=saldo,
        lebar_pemasukan=lebar_pemasukan,
        lebar_pengeluaran=lebar_pengeluaran
    )


@app.route("/transaksi")
def halaman_transaksi():
    """
    Menampilkan seluruh data transaksi.
    """

    transaksi = baca_transaksi()

    return render_template(
        "transaksi.html",
        transaksi=transaksi
    )


@app.route("/transaksi/tambah", methods=["POST"])
def tambah():
    """
    Menerima form dan menyimpan transaksi baru.
    """

    transaksi = baca_transaksi()

    tanggal = request.form.get("tanggal", "")
    keterangan = request.form.get("keterangan", "").strip()
    kategori = request.form.get("kategori", "").strip()
    jenis = request.form.get("jenis", "")
    jumlah = request.form.get("jumlah", "")

    if not tanggal or not keterangan or not kategori:
        return "Semua data harus diisi.", 400

    if jenis not in ["Pemasukan", "Pengeluaran"]:
        return "Jenis transaksi tidak valid.", 400

    try:
        jumlah = int(jumlah)
    except ValueError:
        return "Jumlah harus berupa angka.", 400

    if jumlah <= 0:
        return "Jumlah harus lebih dari nol.", 400

    id_baru = max(
        [int(item["id"]) for item in transaksi],
        default=0
    ) + 1

    data = Transaksi(
        str(id_baru),
        tanggal,
        keterangan,
        kategori,
        jenis,
        jumlah
    )

    tambah_transaksi(data.ke_dictionary())

    return redirect(url_for("halaman_transaksi"))


@app.route("/transaksi/edit/<id_transaksi>", methods=["GET", "POST"])
def edit_transaksi(id_transaksi):
    """
    Mengubah transaksi berdasarkan ID.
    """

    transaksi = baca_transaksi()

    if request.method == "POST":

        for item in transaksi:
            if item["id"] == id_transaksi:

                item["tanggal"] = request.form["tanggal"]
                item["keterangan"] = request.form["keterangan"].strip()
                item["kategori"] = request.form["kategori"].strip()
                item["jenis"] = request.form["jenis"]

                try:
                    jumlah = int(request.form["jumlah"])
                except ValueError:
                    return "Jumlah harus berupa angka.", 400

                if jumlah <= 0:
                    return "Jumlah harus lebih dari nol.", 400

                item["jumlah"] = jumlah

                if item["jenis"] not in ["Pemasukan", "Pengeluaran"]:
                    return "Jenis transaksi tidak valid.", 400

                simpan_semua(transaksi)

                return redirect(url_for("halaman_transaksi"))

        return "Transaksi tidak ditemukan.", 404

    data = None

    for item in transaksi:
        if item["id"] == id_transaksi:
            data = item
            break

    if data is None:
        return "Transaksi tidak ditemukan.", 404

    return render_template(
        "transaksi.html",
        transaksi=transaksi,
        data_edit=data
    )


@app.route("/transaksi/hapus/<id_transaksi>", methods=["POST"])
def hapus_transaksi(id_transaksi):
    """
    Menghapus transaksi berdasarkan ID.
    """

    transaksi = baca_transaksi()

    transaksi_baru = [
        item for item in transaksi
        if item["id"] != id_transaksi
    ]

    simpan_semua(transaksi_baru)

    return redirect(url_for("halaman_transaksi"))


if __name__ == "__main__":
    app.run(debug=True)
