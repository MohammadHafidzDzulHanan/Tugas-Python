def nilai_akhir(tugas, uts, uas):
    rata_rata = (tugas + uts + uas) / 3
    return round(rata_rata,2)

hasil = nilai_akhir(80, 87, 90)
print("Nilai akhir:", hasil)
