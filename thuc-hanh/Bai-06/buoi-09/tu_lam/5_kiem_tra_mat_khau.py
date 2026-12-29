mat_khau = input("nhap mat khau: ")

co_chu_hoa = False
co_chu_thuong = False
co_chu_so = False
co_dau_cach = False

for ch in mat_khau:
    if ch.isupper():
        co_chu_hoa = True
    elif ch.islower():
        co_chu_thuong = True
    elif ch.isdigit():
        co_chu_so = True
    elif ch.isspace():
        co_dau_cach = True

if (
    len(mat_khau) >= 8
    and co_chu_hoa
    and co_chu_thuong
    and co_chu_so
    and not co_dau_cach
):
    print("Dat")
else:
    print("Khong dat")