list_angka =[7,9,4,0,3,1,5,2,8,6]
n = len(list_angka)

print("\nSelection Naik ")
for i in range(n-1):
    posisi_min = i   
    for j in range(i+1, n):
        if list_angka[j] < list_angka[posisi_min]:
            posisi_min = j
    
    temp = list_angka[i]
    list_angka[i] = list_angka[posisi_min]
    list_angka[posisi_min] = temp

    print(list_angka)
print(f"List yang sudah urut : {list_angka}")





print("\nSelection Turun ")
for i in range(n-1):
    posisi_min = i   
    for j in range(i+1, n):
        if list_angka[j] > list_angka[posisi_min]:
            posisi_min = j
    
    temp = list_angka[i]
    list_angka[i] = list_angka[posisi_min]
    list_angka[posisi_min] = temp
aa
    print(list_angka)
print(f"List yang sudah urut : {list_angka}")

