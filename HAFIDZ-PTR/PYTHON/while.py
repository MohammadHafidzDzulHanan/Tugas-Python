while True:
    angka = int(input("Masukkan angka : "))

    if angka == 0:
        print("Program berhenti.")
        break
    elif angka < 0:
        print("Masukkan angka positif!")
        continue
    else:
        print("Anda memasukkan angka :", angka)
