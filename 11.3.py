def cariKataUnik(filename):
    handle = open(filename, 'r')
    teks = handle.read()
    handle.close()

    kata_list = teks.lower().strip().split()
    unik = []
    for kata in kata_list:
        if kata not in unik:
            unik.append(kata)
    print("Kata unik:")
    for k in unik:
        print(k)

cariKataUnik("artikel.txt")