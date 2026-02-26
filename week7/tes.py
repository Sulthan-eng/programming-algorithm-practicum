def bubble_sort(data):
    n = len(data)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]

n = int(input("Masukkan jumlah mahasiswa: "))
nilai = []

for i in range(n):
    skor = float(input(f"Masukkan nilai mahasiswa ke-{i+1}: "))
    nilai.append(skor)

print("\nDaftar nilai sebelum diurutkan:")
print(nilai)

bubble_sort(nilai)
print("\nNilai setelah diurutkan (terendah ke tertinggi):")
print(nilai)

nilai.sort(reverse=True)
print("\nNilai setelah diurutkan (tertinggi ke terendah):")
print(nilai)





def selection_sort_desc(data):
    n = len(data)
    for i in range(n):
        max_index = i
        for j in range(i + 1, n):
            if data[j][1] > data[max_index][1]: 
                max_index = j
        data[i], data[max_index] = data[max_index], data[i]

mahasiswa = [
    ["Andi", 75],
    ["Budi", 90],
    ["Cici", 80],
    ["Dedi", 60]
]

print("Data sebelum diurutkan:")
for m in mahasiswa:
    print(m)

selection_sort_desc(mahasiswa)

print("\nData setelah diurutkan dari nilai tertinggi ke terendah:")
for m in mahasiswa:
    print(m)