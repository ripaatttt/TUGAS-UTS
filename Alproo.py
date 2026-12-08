# Aplikasi Kasir Satu Jenis Paket

# Input: tuple produk (nama, harga) dan jumlah pembelian
produk = ("Paket Kabel", 25000)
jumlah = 5

nama, harga = produk

# Hitung subtotal
subtotal = harga * jumlah

# Satu if-else untuk menentukan diskon
if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

# Hitung total bayar
bayar = subtotal - diskon

# Tampilkan nota: nama rata kiri, angka rata kanan, 2 desimal
print("=== NOTA PEMBELIAN ===")
print(f"{'Paket':<10}: {nama:<15}")
print(f"{'Jumlah':<10}: {jumlah:>12d}")
print(f"{'Harga':<10}: {harga:>12.2f}")
print(f"{'Subtotal':<10}: {subtotal:>12.2f}")
print(f"{'Diskon':<10}: {diskon:>12.2f}")
print(f"{'Bayar':<10}: {bayar:>12.2f}")