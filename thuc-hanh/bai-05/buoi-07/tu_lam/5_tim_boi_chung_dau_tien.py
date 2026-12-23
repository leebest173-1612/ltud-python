a = int(input("nhap so 1:"))
b = int(input("nhap so 2:"))

x = max(a, b)
while True:
    if x % a == 0 and x % b == 0:
        print(x)
        break
    x += 1