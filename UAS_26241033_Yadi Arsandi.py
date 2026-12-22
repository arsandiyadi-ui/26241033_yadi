# 1. Variabel
batas_lulus = 70
batas_kehadiran = 80

# 2. Input data dari pengguna
nama = input("Masukkan nama: ")
nim = input("Masukkan NIM: ")
nilai_tugas = float(input("Masukkan nilai tugas: "))
nilai_uts = float(input("Masukkan nilai UTS: "))
nilai_uas = float(input("Masukkan nilai UAS: "))
kehadiran = float(input("Masukkan kehadiran (%): "))

# 3. Operasi aritmatika
nilai_akhir = (nilai_tugas * 0.3) + (nilai_uts * 0.3) + (nilai_uas * 0.4)

# 4. Komparasi
nilai_cukup = nilai_akhir >= batas_lulus
hadir_cukup = kehadiran >= batas_kehadiran

# 5. Logika Boolean
lulus = nilai_cukup and hadir_cukup
tidak_lulus = not lulus
perlu_remedial = nilai_akhir < batas_lulus or kehadiran < batas_kehadiran

# 6. IF, Elif, dan Else
if nilai_akhir >= 85:
    huruf = "A"
elif nilai_akhir >= 70:
    huruf = "B"
elif nilai_akhir >= 55:
    huruf = "C"
else:
    huruf = "D"

if lulus:
    status = "Lulus"
else:
    status = "Tidak Lulus"

print("========== HASIL UAS ==========")
print("Nama :", nama.title())
print("NIM :", nim)
print("Nilai Akhir :", nilai_akhir)
print("Kehadiran :", str(kehadiran) + "%")
print("Nilai Cukup :", nilai_cukup)
print("Hadir Cukup :", hadir_cukup)
print("Lulus (and) :", lulus)
print("Tidak Lulus (not) :", tidak_lulus)
print("Perlu Remedial (or) :", perlu_remedial)
print("Nilai Huruf :", huruf)
print("Status :", status)
print("===============================")