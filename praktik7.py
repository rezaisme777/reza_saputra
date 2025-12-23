angka_cari = 7
list_angka = [1, 3, 5, 9]
i = 0

while i < len(list_angka):
    if list_angka[i] == angka_cari:
        print(f"Ditemukan di indeks {i}")
        break
    i += 1
else:
    print("Angka tidak ditemukan")
