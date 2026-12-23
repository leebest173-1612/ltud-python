tong = 0.0
dem = 0

while True:
    diem = float(input("nhap diem 0->10 ,-1 de dung nhap: "))
    if diem == -1:
        break
    if 0 <= diem <= 10:
        tong += diem
        dem += 1

print(dem)
if dem == 0:
    print("Khong co")
else:
    print(f"{tong / dem:.2f}")