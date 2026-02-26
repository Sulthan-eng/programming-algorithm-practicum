

#no 1
try:    
    angka1 = float(input("angka 1: "))
    angka2 = float(input("angka 2: "))

    bagi = angka1/angka2
    print("Hasil bagi = ", bagi)
except ValueError:
    print("Input angka ges")
except ZeroDivisionError:
    print("jangan masukin 0 di angka 2")

#no 2
try: 
    usia = int(input("masukkan usia anda : "))
    print("usia anda ", usia)

    if usia > 150:
        print("anda panjang umur")
except ValueError:
    print("MASUKIN ANGKA KOCAK")