print("=== Menentukan Predikat Nilai ===")

while True:
    nilai = int(input("Masukkan nilai anda: "))

    # keluar
    if nilai == 0:
        print("Program selesai, terima kasih!")
        break

    # seleksi predikat
    if 90 <= nilai <= 100:
        predikat = "A"
    elif 85 <= nilai <= 89:
        predikat = "B"
    elif 1 <= nilai < 85:
        predikat = "C"
    else:
        predikat = "Nilai tidak valid"

    print(f"Nilai anda: {nilai}, Predikat: {predikat}\n")
