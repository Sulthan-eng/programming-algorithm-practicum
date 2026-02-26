# List merupakan kumpulan data

#kumpulan data angka
data_angka = [1,2,3]
print(data_angka)

#kumpulan data string
data_string = ["ogah", "ucup", "nia"]
print(data_string)

#kumpulan bool
data_bool = [True, False, False, True]
print(data_bool)

#kumpulan campur
data_campur = [1,"walah cape",2, "laprak","andi", True]
print(data_campur)

#cara alternatif buat list
data_range = range(0,10,2)   #3 ini increment alias kelipatan 3 aja
print(data_range)
data_list = list(data_range)
print(data_list)

#buat list dengan for loop (list comprehension)
list_for_1 = [i for i in range(0,10)]
list_for = [i**3 for i in range(0,10)]
print("\nlist_for : ", list_for)           #gbs kuadrat di print, bisanya di dalamnya


#buat list pake for pake if
list_for_if = [i for i in range(0,10) if i!= 5]
print(list_for_if)

list_for_if2 = [i for i in range(0,10) if i%2 == 0]
print(list_for_if2)
