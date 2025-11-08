nilai = int(input("Masukkan nilai anda: "))

if nilai < 70:
    print("Kurang Baik")
elif 70 <= nilai <= 80:
    print("Cukup")
elif 81 <= nilai <= 90:
    print("Baik")
else:
    print("Sangat Baik")
