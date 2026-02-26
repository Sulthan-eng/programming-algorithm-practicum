# def hai():
#     #tampil hai semua
#     print("hai semua")
#     print("apakabar")
#     print("semoga baik")

# hai()  


print("Fungsi dgn argumen (input/parameter/argumen)")  #bisa diisi dgn input

def fungsiAku(nama):
    #fungsi ini nerima input variable nama
    print(f"Selamat pagi {nama} ku sayang")
    print("kamu cantik bgt deh", nama)

fungsiAku("Babe")

print("\nProgram tambah")
def tambah(angka1, angka2):
    
    hasil = angka1 + angka2
    print(f"hasil tambah antara {angka1} + {angka2} = ",hasil)

input_angka1 = int(input("masukkan angka pertama : "))
input_angka2 = int(input("masukkan angka kedua : "))
angka1 = input_angka1
angka2 = input_angka2
tambah(angka1, angka2)



print("\nProgram dgn List")
def say_hi(listMaba):  #saat alproRKA masuk ke say_hi, variabelnya berubah jadi listMaba = alproRKA
    data_peserta = listMaba.copy()
    for isi in data_peserta:
        print("Selamat datang di alpro", isi)
        print("Semoga kalian mencintai alpro", isi)

alproRKA = ["Aku","Saya","Dia","Kamu"]
say_hi(alproRKA)