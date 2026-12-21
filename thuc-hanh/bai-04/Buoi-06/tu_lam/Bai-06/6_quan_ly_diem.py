from hoc_tap.tinh_diem import tinh_trung_binh
from hoc_tap.xep_loai import xep_loai

a = float(input("nhap diem mon 1: "))
b = float(input("nhap diem mon 2: "))
c = float(input("nhap diem mon 3: "))

dtb = tinh_trung_binh(a, b, c)
loai = xep_loai(dtb)
print(f"{dtb:.2f}")
print(loai)