def hitung_rata(nilai):
    total = 0
    for n in nilai:
        total += n #bug disini
    rata = total/len(nilai)
    return rata

nilai_mahasiswa = [80, 90, 70, 85]
print("rata-rata nilai:", hitung_rata(nilai_mahasiswa))