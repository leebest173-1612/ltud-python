n = int(input("nhap so n: "))
tim_thay = False

for a in range(1, n + 1):
    for b in range(a + 1, n + 1):
        if a + b == n:
            print(f"{a} {b}")
            tim_thay = True

if not tim_thay:
    print("Khong co")