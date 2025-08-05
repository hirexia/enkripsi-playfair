# input disini
plaintext_input = "JAJAN PINGGIR JALAN"
kunci_input = "MURAH DAN BANYAK PILIHAN"

# bersihin inputan (kapital, spasi, j jadi i)
plaintext = plaintext_input.lower().replace(" ", "").replace("j", "i")
kunci = kunci_input.lower().replace(" ", "").replace("j", "i")

# dibuat berpasang2an
pair = []
i = 0
while i < len(plaintext):
    a = plaintext[i]

    if i + 1 < len(plaintext):
        b = plaintext[i + 1]
        if a == b:
            pair.append([a, 'z'])
            i += 1
            #kalo kembar disisip z
        else:
            pair.append([a, b])
            i += 2
            #kalo ga kembar dipasangin biasa
    else:
        pair.append([a, 'z'])
        i += 1
        #kalo terakhir sendiri ditambahin z

# plaintext sanitized readable
processed_plaintext = ""
for x in pair:
    a, b = x    
    processed_plaintext += a + b + ' '

# siapin kunci buat masuk ke tabel enkripsi 
tabel = []
for char in kunci:
    if char not in tabel:
        tabel.append(char)

# ngisi huruf alfabet sisanya pake ascii
alfabet = [chr(i) for i in range (97,123)]

for char in alfabet:
    if char not in tabel:
        if char == 'j':
            continue
        # ignore huruf j
        else:
            tabel.append(char)

# buat tabel enkripsi dan masukin kunci 
matrix = []
for i in range(0, 25, 5):
    matrix.append(tabel[i:i+5])

# proses enkripsi
ciphertext = ""

for siapgoreng in pair:
    a, b = siapgoreng

    # cari posisi huruf a dan b dalam matriks
    for bar in range(5):
        for kol in range(5):
            if matrix[bar][kol] == a:
                bar1, kol1 = bar, kol
            if matrix[bar][kol] == b:
                bar2, kol2 = bar, kol

    # enkripsi substitusi
    if bar1 == bar2:
        # sebaris digeser ke kanan
        a_digoreng = matrix[bar1][(kol1 + 1) % 5]
        b_digoreng = matrix[bar2][(kol2 + 1) % 5]
    elif kol1 == kol2:
        # sekolom digeser ke bawah
        a_digoreng = matrix[(bar1 + 1) % 5][kol1]
        b_digoreng = matrix[(bar2 + 1) % 5][kol2]
    else:
        # silang diagonal
        a_digoreng = matrix[bar1][kol2]
        b_digoreng = matrix[bar2][kol1]

    ciphertext += a_digoreng + b_digoreng

# output
print("Plaintext (asli)     :", plaintext_input)
print("Plaintext (diproses) :", processed_plaintext)
print("Kunci (bersih)       :", kunci_input)
print("Matriks Playfair     :")
for row in matrix:
    print("                      ", row)
print("Ciphertext           :", ciphertext)