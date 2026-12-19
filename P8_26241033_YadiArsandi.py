nama = input("Masukkan nama: ")
nim = input("Masukkan NIM: ")

dua_digit = nim[-2:]
angka = int(dua_digit)

print("========== ANALISIS NIM ==========")
print("Nama :", nama.title())
print("NIM :", nim)
print("Dua digit akhir:", dua_digit)

if angka % 2 == 0:
    print("Jenis bilangan : Genap")
else:
    print("Jenis bilangan : Ganjil")

if angka >= 50:
    print("Kategori angka : 50 atau lebih")
else:
    print("Kategori angka : Kurang dari 50")

print("=================================")