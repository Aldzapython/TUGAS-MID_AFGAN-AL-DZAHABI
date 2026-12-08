# Nama = Afgan Al Dzahabi
# NIM = 22615024
# Kelas = A
# Prodi = Sistem dan Teknologi Informasi

print("=" * 30)
peserta_awal = ["Eko", "Fani", "Gilang"]
peserta_baru = "Hana"
lokasi = "peserta_praktikum.txt"

with open(lokasi, "w", encoding="utf-8") as file:
    for nama in peserta_awal:
        file.write(nama + "\n")

with open(lokasi, "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

with open(lokasi, "r", encoding="utf-8") as file:
    isi = file.read()
print("ISI FILE peserta_praktikum.txt")
print(isi, end="")
print("=" * 30)



