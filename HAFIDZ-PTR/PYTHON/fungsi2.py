def hitungluas(panjang, lebar):
    luas = panjang * lebar
    return luas

def hitungkeliling(panjang, lebar):
    keliling = 2 * (panjang + lebar)
    return keliling

panjang = int(input("Masukkan panjang: "))
lebar = int(input("Masukkan lebar: "))

luas = hitungluas(panjang, lebar)
keliling = hitungkeliling(panjang, lebar)

print(f"\nLuas persegi panjang: {luas}")
print(f"Keliling persegi panjang: {keliling}")
