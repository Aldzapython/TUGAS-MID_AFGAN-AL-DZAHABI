# Nama = Afgan Al Dzahabi
# NIM = 22615024
# Kelas = A
# Prodi = Sistem dan Teknologi Informasi

antrean = ["Andi", "Budi", "Citra"]
nama_baru = "Dinda"
nama_prioritas = "Eko"

print("=" * 70)
print("ANTREAN AWAL")
print(antrean)

print("-" * 70)
antrean.append(nama_baru)
print("Setelah ditambah di belakang (nama baru):", antrean)

antrean.insert(0, nama_prioritas)
print("Setelah disisipkan di depan (nama prioritas):", antrean)

print("-" * 70)
dilayani = antrean.pop(0)
print("Yang dilayani    :", dilayani)
print("Sisa antrean     :", antrean)
print("Jumlah tersisa   :", len(antrean))
print("Dua nama terdepan:", antrean[:2])
print("=" * 70)
print("\n")

antrean = ["Fani", "Gilang", "Hana"]
nama_baru = "Indra"
nama_prioritas = "Joko"

print("=" * 70)
print("ANTREAN AWAL")
print(antrean)

print("-" * 70)
antrean.append(nama_baru)
print("Setelah ditambah di belakang (nama baru):", antrean)

antrean.insert(0, nama_prioritas)
print("Setelah disisipkan di depan (nama prioritas):", antrean)

print("-" * 70)
dilayani = antrean.pop(0)
print("Yang dilayani    :", dilayani)
print("Sisa antrean     :", antrean)
print("Jumlah tersisa   :", len(antrean))
print("Dua nama terdepan:", antrean[:2])
print("=" * 70)



