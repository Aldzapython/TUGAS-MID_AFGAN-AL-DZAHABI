# Nama = Afgan Al Dzahabi
# NIM = 22615024
# Kelas = A
# Prodi = Sistem dan Teknologi Informasi

nama = input("Masukkan nama   : ")
nim = input("Masukkan NIM    : ")
kelas = input("Masukkan kelas  : ")

nama = nama.strip().title()
kelas = kelas.strip().upper()

kode = kelas + "-" + nim[-3:]
print("=" *40)
print(f"{'BIODATA':^40}")
print("-" *40)
print(f"Nama  : {nama}")
print(f"NIM   : {nim}")
print(f"Kelas : {kelas}")
print(f"Kode  : {kode}")
print("=" *40)


