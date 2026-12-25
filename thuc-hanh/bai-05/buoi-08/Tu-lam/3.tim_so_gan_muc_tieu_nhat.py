m = int(input("nhap muc tieu: "))
n = int(input("nhap so luong phan tu mang: "))

a = []
for i in range(n):
    a.append(int(input()))

k = a[0]

for i, x in enumerate(a):
    if abs(x - m) < abs(k - m):
        k = x

print(k)
print(abs(k - m))