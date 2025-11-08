def ganjilgenap(angka):
    if angka % 2 == 0:
        return "Genap"
    else:
        return "Ganjil"

while True:
    angka = int(input("Masukkan bilangan : "))

    if angka == 0:
        print("Program selesai.")
        break
    
    elif angka < 0:
        print("Masukkan angka positif!\n")

    else:
        hasil = ganjilgenap(angka)
        print(f"Bilangan {angka} adalah {hasil}\n")
