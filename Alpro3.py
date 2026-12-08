# Aplikasi Rekap Nilai

# Input: list berisi 3 tuple (nama, tugas, kuis)
data = [("Ayu", 80, 90), ("Budi", 75, 85), ("Citra", 90, 88)]

total = 0

# Header tabel
print(f"{'Nama':<10}{'Tugas':>8}{'Kuis':>8}{'Akhir':>8}")
print("-" * 34)

# Satu loop untuk memproses semua tuple
for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir
    print(f"{nama:<10}{tugas:>8.2f}{kuis:>8.2f}{akhir:>8.2f}")

# Hitung rata-rata nilai akhir kelas
rata = total / len(data)

print("-" * 34)
print(f"Rata-rata nilai akhir kelas: {rata:.2f}")