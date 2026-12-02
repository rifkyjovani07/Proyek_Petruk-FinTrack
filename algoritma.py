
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
    Mengurutkan transaksi menggunakan Bubble Sort.
    """

    data_urut = data.copy()
    arah = opsi.get("arah", "naik")

    n = len(data_urut)

    for i in range(n - 1):
        for j in range(n - 1 - i):

            nilai_kiri = data_urut[j][berdasarkan]
            nilai_kanan = data_urut[j + 1][berdasarkan]

            if berdasarkan == "jumlah":
                nilai_kiri = int(nilai_kiri)
                nilai_kanan = int(nilai_kanan)

            if arah == "naik":
                if nilai_kiri > nilai_kanan:
                    data_urut[j], data_urut[j + 1] = (
                        data_urut[j + 1],
                        data_urut[j]
                    )

            else:
                if nilai_kiri < nilai_kanan:
                    data_urut[j], data_urut[j + 1] = (
                        data_urut[j + 1],
                        data_urut[j]
                    )

    return data_urut
