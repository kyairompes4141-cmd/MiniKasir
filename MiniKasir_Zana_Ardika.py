# Program Mini Kasir dan Pemecah Kembalian
# Nama: ZANA ARDIKA
# NIM : 260305038

print("=== MINI KASIR ===")
nama_barang = input("Nama barang       : ")
harga_satuan = int(input("Harga satuan (Rp) : "))
jumlah_beli = int(input("Jumlah beli       : "))
uang_bayar = int(input("Uang pembayaran   : "))

total_belanja = harga_satuan * jumlah_beli
kembalian = uang_bayar - total_belanja

# Pemecahan kembalian dilakukan bertahap tanpa perulangan
sisa_20000 = divmod(kembalian, 20000)
lembar_20000 = sisa_20000[0]
sisa_5000 = divmod(sisa_20000[1], 5000)
lembar_5000 = sisa_5000[0]
sisa_1000 = divmod(sisa_5000[1], 1000)
lembar_1000 = sisa_1000[0]
sisa_500 = divmod(sisa_1000[1], 500)
koin_500 = sisa_500[0]
sisa_100 = divmod(sisa_500[1], 100)
koin_100 = sisa_100[0]

print("\\n=== STRUK PEMBAYARAN ===")
print("Barang            :", nama_barang)
print("Harga satuan      : Rp", format(harga_satuan, ","))
print("Jumlah            :", jumlah_beli)
print("Total belanja     : Rp", format(total_belanja, ","))
print("Uang pembayaran   : Rp", format(uang_bayar, ","))
print("Kembalian         : Rp", format(kembalian, ","))
print("\\nRincian pecahan kembalian:")
print("Rp20.000          :", lembar_20000, "lembar")
print("Rp5.000           :", lembar_5000, "lembar")
print("Rp1.000           :", lembar_1000, "lembar")
print("Rp500             :", koin_500, "koin")
print("Rp100             :", koin_100, "koin")
