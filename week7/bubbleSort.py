list_angka = [7,9,4,0,3,1,5,2,8,6]
n = len(list_angka)
#print(n)   tampil panjang list

print("\n==Bubble naik==")
for i in range(n-1):    #loop luar
    for j in range(n-1-i):
        if(list_angka[j] > list_angka[j+1]):
            temp = list_angka[j]
            list_angka[j] = list_angka[j+1]
            list_angka[j+1] = temp
    print(list_angka)
print(f"List yang sudah urut : {list_angka}")

print("\n==Bubble turun ==")
for i in range(n-1):
    for j in range(n-1-i):
        if(list_angka[j] < list_angka[j+1]):
            temp = list_angka[j]
            list_angka[j] = list_angka[j+1]
            list_angka[j+1] = temp
    print(list_angka)
print(f"List yang sudah urut : {list_angka}")