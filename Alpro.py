# Aplikasi Pembuat Kartu Peserta

# Input
nama = input("Masukkan nama  : ")
nim = input("Masukkan NIM   : ")
kelas = input("Masukkan kelas : ")

# Pembersihan data
nama = nama.strip().title()
kelas = kelas.strip().upper()

# Membentuk kode peserta: KELAS-tiga karakter terakhir NIM
kode = kelas + "-" + nim[-3:]

# Output dengan label sejajar
print("\n=== KARTU PESERTA ===")
print("Nama  :", nama)
print("NIM   :", nim)
print("Kelas :", kelas)
print("Kode  :", kode)