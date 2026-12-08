# Aplikasi Pengelola Antrean

# Input
antrean = ["Andi", "Budi", "Citra"]
nama_baru = "Dinda"
nama_prioritas = "Eko"

# Tambahkan nama_baru di belakang
antrean.append(nama_baru)

# Sisipkan nama_prioritas di depan
antrean.insert(0, nama_prioritas)

# Layani dan keluarkan orang pertama
dilayani = antrean.pop(0)

# Tampilkan hasil
print("Dilayani       :", dilayani)
print("Sisa antrean   :", antrean)
print("Jumlah tersisa :", len(antrean))
print("Dua terdepan   :", antrean[:2])