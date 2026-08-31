# Latihan 4: Penghitung Harga Akhir Setelah Pajak

def hitung_harga_akhir(harga_barang, persen_pajak):
    jumlah_pajak = harga_barang * (persen_pajak / 100)
    harga_akhir = harga_barang + jumlah_pajak
    return harga_akhir

# Meminta input dari pengguna
harga = float(input("Masukkan harga barang: "))
pajak = float(input("Masukkan persentase pajak: "))

# Memanggil fungsi dan menangkap hasilnya
harga_final = hitung_harga_akhir(harga, pajak)

# Mencetak hasil dengan format 2 desimal
print(f"Harga akhir yang harus dibayar: {harga_final:.2f}")
