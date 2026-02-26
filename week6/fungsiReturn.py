# print("==Fungsi Kuadrat==")
# def kuadrat(x):
#     hasil = x**2
#     return hasil
# y = kuadrat(5)
# print(y)
# print(kuadrat(6))

# z = 10 + kuadrat(8)
# print(f"nilai z : {z}\n")



def fungsi_tambah(angka1,angka2):
    return angka1 + angka2

a = fungsi_tambah(10,8)
print(f"nilai fungsi tambah = {a}\n")



#fungsi return byk
def operasiMTK(angka1,angka2):
    kali = angka1 * angka2
    bagi = angka1/angka2
    kurang = angka1 - angka2
    return kali, bagi, kurang

# kabakur = operasiMTK(8,4)
# print("nilai kali bagi kurang : ", kabakur)
k,b,ku = operasiMTK(9,6)
print(f"hasil kali = {k}")
print(f"hasil bagi = {b}")
print(f"hasil kurang = {ku}")