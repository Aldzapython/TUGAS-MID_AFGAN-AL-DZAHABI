# Nama = Afgan Al Dzahabi
# NIM = 22615024
# Kelas = A
# Prodi = Sistem dan Teknologi Informasi

data1 = [("Ayu", 80, 90),("Budi", 75, 85),("Citra", 90, 88)]
total = 0

print("=" * 37)
print(f"{'REKAP NILAI':^37}")
print("-" * 37)
print(f"{'Nama':<8}{'Tugas':>7}{'Kuis':>7}{'Nilai Akhir':>14}")
print("-" * 37)
for nama, tugas, kuis in data1:
    akhir = 0.6 * tugas + 0.4 * kuis
    total = total + akhir
    print(f"{nama:<8}{tugas:>7}{kuis:>7}{akhir:>14.2f}")

print("-" * 37)
print(f"Rata-rata nilai akhir: {total / len(data1):.2f}")
print("=" * 37)
print("\n")

data2 = [("Dinda", 100, 90),("Eko", 60, 70),("Fani", 85, 75)]
total = 0

print("=" * 37)
print(f"{'REKAP NILAI':^37}")
print("-" * 37)
print(f"{'Nama':<8}{'Tugas':>7}{'Kuis':>7}{'Nilai Akhir':>14}")
print("-" * 37)
for nama, tugas, kuis in data2:
    akhir = 0.6 * tugas + 0.4 * kuis
    total = total + akhir
    print(f"{nama:<8}{tugas:>7}{kuis:>7}{akhir:>14.2f}")

print("-" * 37)
print(f"Rata-rata nilai akhir: {total / len(data2):.2f}")
print("=" * 37)




