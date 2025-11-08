# Fungsi untuk menghitung IMT
def hitung_imt(berat, tinggi):
    return berat / (tinggi ** 2)

# Fungsi untuk menentukan kategori IMT
def kategori_imt(imt):
    if imt < 18.5:
        return "Berat Badan Kurang (Underweight)"
    elif 18.5 <= imt < 25:
        return "Berat Badan Normal (Sehat)"
    elif 25 <= imt < 30:
        return "Berat Badan Berlebih (Overweight)"
    else:
        return "Obesitas"

# Input dari pengguna
nama = input("Masukkan nama Anda: ")
berat = float(input("Masukkan berat badan Anda (dalam kg): "))
tinggi = float(input("Masukkan tinggi badan Anda (dalam meter): "))

# Hitung IMT
imt = hitung_imt(berat, tinggi)

# Tentukan kategori IMT
kategori = kategori_imt(imt)

# Tampilkan hasil
print(f"{nama}, IMT Anda adalah {imt:.2f} kg/m², kategori: {kategori}")
