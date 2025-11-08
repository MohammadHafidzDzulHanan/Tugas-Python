print("=== Menentukan Predikat Nilai ===")

while True:
    nilai = int(input("Masukkan nilai anda: "))

    # kondisi untuk keluar
    if nilai == -1:
        print("Program selesai, terima kasih!")
        break

if 90 <= nilai <= 100:
    predikat = "A"
elif 85 <= nilai <= 89:
    predikat = "B"
elif nilai < 85:
    predikat = "C"
else:
    predikat = "Nilai tidak valid"

print(f"Predikat anda: {predikat}")

nilai = int(input("Masukkan nilai anda: "))

if 90 <= nilai <= 100:
    predikat = "A"
elif 85 <= nilai <= 89:
    predikat = "B"
elif nilai < 85:
    predikat = "C"
else:
    predikat = "Nilai tidak valid"

print(f"Predikat anda: {predikat}")

nilai = int(input("Masukkan nilai anda: "))

if 90 <= nilai <= 100:
    predikat = "A"
elif 85 <= nilai <= 89:
    predikat = "B"
elif nilai < 85:
    predikat = "C"
else:
    predikat = "Nilai tidak valid"

print(f"Predikat anda: {predikat}")
