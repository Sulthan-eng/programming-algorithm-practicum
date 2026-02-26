


jarak = int(input("masukkan jarak : "))
if jarak <= 2:
    print("tarif = 10000")
elif jarak <= 5 :
    print("tarif = 20000")
elif jarak >= 5:
    tambahan = 20000 + (jarak - 5 ) * 3000
    print("tarif ", tambahan)
else :
    print("g naik")

nilai = int(input("masuk : "))

if nilai >= 85:
    print("A")
elif nilai >= 70-84:
    print("B")
elif nilai >= 55-69:
    print("C")
elif nilai <= 55:
    print("D")
else : print("tidak lulus")