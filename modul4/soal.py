#Soal 1 - nomor antrian 1 sampai 10
# angka = 0
# for angka in range (1, 11):
#     print("Nomor Antrian:", angka)

nomor_antrian = range (1, 11)
for angka in nomor_antrian:
    print("Nomor Antrian:", angka)

 #soal 2 - menghitung nilai siswa dan rata-rata
# ke 1 = 80
# ke 2 = 75
# ke 3 = 

jumlah_nilai = 5
total = 0 
for i in range ( 1, jumlah_nilai +1):
    nilai_siswa = int(input("masukan nilai siswa ke-{i}"))
    total += (nilai_siswa)
    rata-rata = total / jumlah_nilai 

#soal 3 - diskon pelanggan ke 3,6,9 dst dapat diskon 10%, 
# pelanggan ke 55,10,15,dst diskon 20 %. 
# pelanggan kelipatan 3 dan 5 sekaligus (15,30 dst) diskon 50 %. 
# dari 30 pelanggan beserta diskonnya.

# pelanggan = range (1, 31)
# i = 1 * 3 
# print ("pelanggan ke-{i} mendapat diskon ")

for pelanggan  in range ( 1, 31):
    diskon = 0

    if pelanggan % 15 == 0:
        diskon = 15
    elif pelanggan % 5 == 0:
        diskon = 20
    elif pelanggan % 3 == 0:
        diskon = 10 
    print("pelanggan ke-{pelanggan:2 } mendpatkan diskon {diskon}")
    