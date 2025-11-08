def hitung_rata_rata(nilai):
    total = sum(nilai)
    rata_rata = total / len(nilai)
    return round(rata_rata,2)

nilaitugas = int(input("Masukkan nilai tugas : "))
nilaipts = int(input("Masukkan nilai PTS : "))
nilaiuas = int(input("Masukkan nilai UAS : "))

nilai_siswa = [nilaitugas,nilaipts,nilaiuas]

rata = hitung_rata_rata(nilai_siswa)

print(f"Rata-rata : {rata}")
