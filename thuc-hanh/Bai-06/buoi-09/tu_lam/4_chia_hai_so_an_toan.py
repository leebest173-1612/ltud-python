s_tu = input("nhap tu: ").strip()
s_mau = input("nhap mau: ").strip()

try:
    tu = float(s_tu)
    mau = float(s_mau)
    thuong = tu / mau
except ValueError:
    print("Du lieu sai")
except ZeroDivisionError:
    print("Khong chia duoc")
else:
    print(f"{thuong:.2f}")