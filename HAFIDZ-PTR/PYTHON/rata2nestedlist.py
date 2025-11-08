data_siswa = [
    ["Hafidz", 91, 93, 87, 90, 85],
    ["Idham", 90, 88, 89, 94, 82],
    ["El", 90, 88, 85, 93, 92],
    ["Hanif", 86, 88, 91, 91, 83],
    ["Azriel", 85, 82, 80, 88, 86]
]

print("Nama\tMTK\tBING\tBINDO\tAgama\tKejuruan\tRata-rata")
print("-" * 66)

for siswa in data_siswa:
    nama = siswa[0]
    nilai = siswa[1:]
    rata = sum(nilai) / len(nilai)
    print(f"{nama}\t{siswa[1]}\t{siswa[2]}\t{siswa[3]}\t{siswa[4]}\t{siswa[5]}\t\t{rata:.2f}")
