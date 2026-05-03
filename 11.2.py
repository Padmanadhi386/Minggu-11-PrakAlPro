def rata_rata():
    print("Hitung rata-rata, inputnya adalah bilangan kemudian 'done' untuk selesai")
    bilangan = []
    while True:
        bil = input("Masukkan Bilangan:")
        if bil.lower() == "done":
            break
        try:
            angka = float(bil)
            bilangan.append(angka)
        except:
            print("Input tidak valid!")

    if len(bilangan) > 0:
         rata2 = sum(bilangan) / len(bilangan)
         print("Rata-rata:", round(rata2, 2))
    else:
        print("Gaada datanya")

rata_rata()