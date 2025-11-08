nilai_siswa = ["Mohammad Hafidz Dzul Hanan", "X SIJA 2", 92, 87, 79, 97, 81]

nama = nilai_siswa[0]
kelas = nilai_siswa[1]

n1 = nilai_siswa[2]
n2 = nilai_siswa[3]
n3 = nilai_siswa[4]
n4 = nilai_siswa[5]
n5 = nilai_siswa[6]

jumlah_sangat_baik = 0
jumlah_baik = 0
jumlah_cukup = 0

print(f"Nama  : {nama}")
print(f"Kelas : {kelas}")
print("===== Hasil=====")


if 90 <= n1 <= 100 :
    print(f"Nilai {n1} -> Sangat Baik")
    jumlah_sangat_baik =+ 1
elif 80 <= n1 <= 89 :
    print(f"Nilai {n1} -> Baik")
    jumlah_baik += 1
else:
    print(f"Nilai {n1} -> Cukup")
    jumlah_cukup += 1

if 90 <= n2 <= 100 :
    print(f"Nilai {n2} -> Sangat Baik")
    jumlah_sangat_baik += 1
elif 80 <= n2 <= 89 :
    print(f"Nilai {n2} -> Baik")
    jumlah_baik += 1
else:
    print(f"Nilai {n2} -> Cukup")
    jumlah_cukup += 1

if 90 <= n3 <= 100 :
    print(f"Nilai {n3} -> Sangat Baik")
    jumlah_sangat_baik += 1
elif 80 <= n3 <= 89 :
    print(f"Nilai {n3} -> Baik")
    jumlah_baik += 1
else:
    print(f"Nilai {n3} -> Cukup")
    jumlah_cukup += 1

if 90 <= n4 <= 100 :
    print(f"Nilai {n4} -> Sangat Baik")
    jumlah_sangat_baik += 1
elif 80 <= n4 <= 89 :
    print(f"Nilai {n4} -> Baik")
    jumlah_baik += 1
else:
    print(f"Nilai {n4} -> Cukup")
    jumlah_cukup += 1


if 90 <= n5 <= 100 :
    print(f"Nilai {n5} -> Sangat Baik")
    jumlah_sangat_baik += 1
elif 80 <= n5 <= 89 :
    print(f"Nilai {n5} -> Baik")
    jumlah_baik += 1
else:
    print(f"Nilai {n5} -> Cukup")
    jumlah_cukup += 1




print("\nRekapitulasi:")
print(f"Jumlah Sangat Baik = {jumlah_sangat_baik}")
print(f"Jumlah Baik        = {jumlah_baik}")
print(f"Jumlah Cukup       = {jumlah_cukup}")
