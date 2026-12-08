# Nama = Afgan Al Dzahabi
# NIM = 22615024
# Kelas = A
# Prodi = Sistem dan Teknologi Informasi

print("=" * 43)
print(f"{'List Barang':^43}")
print("-" * 43)
print("1. Paket kabel, seharga  = Rp 25000")
print("2. Paket sensor, seharga = Rp 37500.50")
print("-" * 43)
pilihan = input("Pilih barang yang ingin anda beli (1-2) :")
jumlah = float(input("Masukkan jumlah barang : "))
print("=" * 43)
print("\n")


if pilihan == "1":
    produk1 = ("Paket kabel", 25000)
    subtotal = produk1[-1] * jumlah
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0
    

elif pilihan == "2":
    produk2 = ("Paket sensor", 37500.50)
    subtotal = produk2[-1] * jumlah
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0
      
bayar = subtotal - diskon
print("=" * 43)
print(f"{'NOTA PEMBELIAN':^43}")
print("-" * 43)
print(f"{'Subtotal'.ljust(20)} : Rp {f'{subtotal:.2f}':>15}")
print(f"{'Diskon'.ljust(20)} : Rp {f'{diskon:.2f}':>15}")
print("-" * 43)
print(f"{'Total pembayaran'.ljust(20)} : Rp {f'{bayar:.2f}':>15}")
print("=" * 43)



