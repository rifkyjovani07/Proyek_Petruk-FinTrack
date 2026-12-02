
from flask import Flask, render_template, request, redirect, url_for, flash
from models import Transaksi, ManajemenTransaksi
from storage import baca_transaksi, tambah_transaksi, simpan_semua
from algoritma import linear_search, bubble_sort

app = Flask(__name__)
app.secret_key = "fintrack_secret"


def hitung_keuangan(transaksi):
    """Menghitung ringkasan keuangan menggunakan class ManajemenTransaksi."""

    manajemen = ManajemenTransaksi(transaksi)

    return (
        manajemen.hitung_pemasukan(),
        manajemen.hitung_pengeluaran(),
        manajemen.hitung_saldo()
    )


@app.route("/")
def dashboard():
    """Menampilkan ringkasan keuangan dan transaksi terbaru."""

    try:
        transaksi = baca_transaksi()
    except (OSError, ValueError) as error:
        flash(str(error), "error")
        transaksi = []

    total_pemasukan, total_pengeluaran, saldo = hitung_keuangan(transaksi)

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
    """Menampilkan, mencari, dan mengurutkan transaksi."""

    try:
        transaksi = baca_transaksi()
    except (OSError, ValueError) as error:
        flash(str(error), "error")
        transaksi = []

    kata_kunci = request.args.get("cari", "").strip()
    berdasarkan = request.args.get("berdasarkan", "tanggal")
    arah = request.args.get("arah", "turun")

    if kata_kunci:
        transaksi = linear_search(
            transaksi,
            kata_kunci,
            "keterangan",
            "kategori"
        )

    if berdasarkan not in ["tanggal", "jumlah"]:
        berdasarkan = "tanggal"

    if arah not in ["naik", "turun"]:
        arah = "turun"

    transaksi = bubble_sort(
        transaksi,
        berdasarkan,
        arah=arah
    )

    return render_template(
        "transaksi.html",
        transaksi=transaksi,
        data_edit=None,
        kata_kunci=kata_kunci,
        berdasarkan=berdasarkan,
        arah=arah
    )


@app.route("/transaksi/tambah", methods=["POST"])
def tambah():
    """Menerima form dan menyimpan transaksi baru."""

    try:
        transaksi = baca_transaksi()

        tanggal = request.form.get("tanggal", "")
        keterangan = request.form.get("keterangan", "").strip()
        kategori = request.form.get("kategori", "").strip()
        jenis = request.form.get("jenis", "")
        jumlah = request.form.get("jumlah", "")

        if not tanggal or not keterangan or not kategori:
            flash("Semua data harus diisi!", "error")
            return redirect(url_for("halaman_transaksi"))

        if jenis not in ["Pemasukan", "Pengeluaran"]:
            flash("Jenis transaksi tidak valid!", "error")
            return redirect(url_for("halaman_transaksi"))

        try:
            jumlah = int(jumlah)
        except ValueError:
            flash("Jumlah harus berupa angka!", "error")
            return redirect(url_for("halaman_transaksi"))

        if jumlah <= 0:
            flash("Jumlah harus lebih dari nol!", "error")
            return redirect(url_for("halaman_transaksi"))

        manajemen = ManajemenTransaksi(transaksi)
        saldo = manajemen.hitung_saldo()

        if jenis == "Pengeluaran" and jumlah > saldo:
            flash("Saldo tidak mencukupi!", "error")
            return redirect(url_for("halaman_transaksi"))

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

        flash("Transaksi berhasil ditambahkan!", "success")

    except (OSError, ValueError) as error:
        flash(str(error), "error")

    return redirect(url_for("halaman_transaksi"))


@app.route("/transaksi/edit/<id_transaksi>", methods=["GET", "POST"])
def edit_transaksi(id_transaksi):
    """Mengubah transaksi berdasarkan ID."""

    try:
        transaksi = baca_transaksi()
    except (OSError, ValueError) as error:
        flash(str(error), "error")
        return redirect(url_for("halaman_transaksi"))

    if request.method == "POST":

        for item in transaksi:
            if item["id"] == id_transaksi:

                tanggal = request.form.get("tanggal", "")
                keterangan = request.form.get("keterangan", "").strip()
                kategori = request.form.get("kategori", "").strip()
                jenis = request.form.get("jenis", "")

                if not tanggal or not keterangan or not kategori:
                    flash("Semua data harus diisi!", "error")
                    return redirect(url_for("edit_transaksi", id_transaksi=id_transaksi))

                if jenis not in ["Pemasukan", "Pengeluaran"]:
                    flash("Jenis transaksi tidak valid!", "error")
                    return redirect(url_for("edit_transaksi", id_transaksi=id_transaksi))

                try:
                    jumlah = int(request.form.get("jumlah", ""))
                except ValueError:
                    flash("Jumlah harus berupa angka!", "error")
                    return redirect(url_for("edit_transaksi", id_transaksi=id_transaksi))

                if jumlah <= 0:
                    flash("Jumlah harus lebih dari nol!", "error")
                    return redirect(url_for("edit_transaksi", id_transaksi=id_transaksi))

                transaksi_lain = [
                    data for data in transaksi
                    if data["id"] != id_transaksi
                ]

                manajemen = ManajemenTransaksi(transaksi_lain)
                saldo = manajemen.hitung_saldo()

                if jenis == "Pengeluaran" and jumlah > saldo:
                    flash("Saldo tidak mencukupi!", "error")
                    return redirect(url_for("edit_transaksi", id_transaksi=id_transaksi))

                item["tanggal"] = tanggal
                item["keterangan"] = keterangan
                item["kategori"] = kategori
                item["jenis"] = jenis
                item["jumlah"] = jumlah

                try:
                    simpan_semua(transaksi)
                except (OSError, ValueError) as error:
                    flash(str(error), "error")
                    return redirect(url_for("halaman_transaksi"))

                flash("Transaksi berhasil diperbarui!", "success")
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
        data_edit=data,
        kata_kunci="",
        berdasarkan="tanggal",
        arah="turun"
    )


@app.route("/transaksi/hapus/<id_transaksi>", methods=["POST"])
def hapus_transaksi(id_transaksi):
    """Menghapus transaksi berdasarkan ID."""

    try:
        transaksi = baca_transaksi()

        transaksi_baru = [
            item for item in transaksi
            if item["id"] != id_transaksi
        ]

        if len(transaksi_baru) == len(transaksi):
            return "Transaksi tidak ditemukan.", 404

        simpan_semua(transaksi_baru)

        flash("Transaksi berhasil dihapus!", "success")

    except (OSError, ValueError) as error:
        flash(str(error), "error")

    return redirect(url_for("halaman_transaksi"))


if __name__ == "__main__":
    app.run(debug=True)
