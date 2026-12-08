# Aplikasi Penyimpanan Daftar Peserta ke File

# Input
peserta_awal = ["Ayu", "Budi", "Citra"]
peserta_baru = "Dinda"

nama_file = "peserta_praktikum.txt"

# Susun teks awal: satu nama per baris, termasuk newline setelah nama terakhir
teks_awal = "\n".join(peserta_awal) + "\n"

# Tulis teks awal ke file dengan mode 'w' (menimpa isi lama)
with open(nama_file, "w", encoding="utf-8") as f:
    f.write(teks_awal)

# Tambahkan peserta_baru dengan mode 'a'
with open(nama_file, "a", encoding="utf-8") as f:
    f.write(peserta_baru + "\n")

# Baca seluruh isi file dengan mode 'r' lalu tampilkan
with open(nama_file, "r", encoding="utf-8") as f:
    isi = f.read()

print(isi)