# Fungsi kunci (lambda) untuk menentukan nilai pembanding tiap kolom.
# jumlah diubah ke int agar 9000 < 15000 (bukan dibandingkan sebagai teks).
FUNGSI_KUNCI = {
    "tanggal": lambda item: item["tanggal"],
    "jumlah": lambda item: int(item["jumlah"]),
}


def linear_search(data, target, *kolom):
    """
    Mencari transaksi berdasarkan kata kunci.
    """

    hasil = []
    target = target.lower()

    if not kolom:
        kolom = ("keterangan", "kategori")

    for index in range(len(data)):
        for nama_kolom in kolom:

            nilai = str(data[index][nama_kolom]).lower()

            if target in nilai:
                hasil.append(data[index])
                break

    return hasil


def bubble_sort(data, berdasarkan="tanggal", **opsi):
    """
    Mengurutkan transaksi menggunakan Bubble Sort (data asli tidak diubah).
    Optimasi: kunci dihitung sekali saja dan berhenti lebih awal bila
    satu putaran tidak ada pertukaran.
    """

    arah = opsi.get("arah", "naik")

    # Kolom selain tanggal/jumlah dibandingkan sebagai teks huruf kecil
    ambil_kunci = FUNGSI_KUNCI.get(
        berdasarkan,
        lambda item: str(item[berdasarkan]).lower()
    )

    # Simpan pasangan (kunci, data) agar kunci tidak dihitung ulang
    pasangan = [(ambil_kunci(item), item) for item in data]
    n = len(pasangan)

    for i in range(n - 1):
        ada_pertukaran = False

        for j in range(n - 1 - i):
            kiri, kanan = pasangan[j][0], pasangan[j + 1][0]
            harus_tukar = kiri > kanan if arah == "naik" else kiri < kanan

            if harus_tukar:
                pasangan[j], pasangan[j + 1] = pasangan[j + 1], pasangan[j]
                ada_pertukaran = True

        if not ada_pertukaran:
            break  # data sudah urut, hentikan lebih awal

    return [item for _, item in pasangan]