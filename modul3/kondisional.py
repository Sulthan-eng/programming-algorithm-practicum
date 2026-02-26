"""
If and Else Statement
Hal yang dibutuhkan :
    1. if
    2. Kondisi
    3. aksi
"""


"""
if kondisi : aksi,  kondisi ini harusnya keluarnya boolean
program selanjutnya 
"""


#1. kondisi dimana dia benarrrr
nama = input("masukkan nama: ")
if(nama == "alis"): 
    print("kamu cakep bangett")
print("terimakasih", nama)


#2. kondisi dimana dia ga bener atau salah atau ELSE STATEMENT
nama = input("masukkan nama: ")
if(nama == "alis"): 
    print("kamu cakep bangett")
else :
    print("ahh kamu bukan alis, kamu ga cakep, bye")


#3. elif atau else if
nama = input("masukkan nama: ")
if(nama == "alis"): 
    print("kamu cakep bangett")
elif(nama == "otong"):
    print("kamu cakep mas")
else :
    print("ahh kamu bukan org yg kukenal, kamu ga cakep, bye")


#4. kondisional bersarang (dalam if ada if lagi)
nilai_ujian = int(input("masukkan nilai ujian: "))
persentase_kehadiran = int(input("masukkan persentase kehadiran: "))

# Memeriksa kelulusan menggunakan if-else bersarang
if nilai_ujian > 75:
    # Masuk ke if bersarang
    if persentase_kehadiran > 80:
        print("Selamat! Anda dinyatakan Lulus.")
    else:
        print("Anda Lulus Bersyarat, karena persentase kehadiran Anda kurang dari 80%.")
else:
    print("Maaf, Anda dinyatakan Tidak Lulus.")


#5. kondisional majemuk
ada_pr = True
hujan = False

if ada_pr == True and hujan == True :
    print("ayo kita main")
else :
    print("di rumah ajah")




print("Program Luas Bangun Datar")
print("1. Luas Persegi")
print("2. Luas Persegi Panjang")
print("3. Luas Segitiga")
print("Silahkan pilih ")
pilihan = int(input("masukkan pilihan anda : "))

if(pilihan == 1):
    sisi = float(input("masukkan sisi persegi : "))
    luas_persegi = sisi ** 2
    print(luas_persegi)
elif(pilihan == 2):
    panjang = float(input("masukkan sisi panjang : "))
    lebar = float(input("masukkan sisi  lebar : "))
    luas_persegi_panjang = panjang * lebar
    print(luas_persegi_panjang)
elif(pilihan == 3):
    alas = float(input("masukkan alas segitiga : "))
    tinggi = float(input("masukkan tinggi : "))
    luas_segitiga = 1/2 * alas * tinggi
    print(luas_segitiga)
else:
    print("silahkan masukkan opsi seperti yang di atas")







#nomor 1
# total_belanja = float(input("masukkan total belanja anda : "))
# if (total_belanja >= 100000):
#     print("anda mendapat bonus minuman")
# else:
#     print("yahh anda ga dapat bonus")

# #nomor 3
# jarak_tempuh = int(input("masukkan jarak tempuh anda (km) : "))
# if(jarak_tempuh <= 2 ):
#     tarif = 10000
# elif(jarak_tempuh <= 5):
#     tarif = 20000
# else:
#     tarif = 20000 + ((jarak_tempuh - 5) * 3000)
# print(tarif)