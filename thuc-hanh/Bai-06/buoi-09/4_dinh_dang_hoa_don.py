ten = input()
gia = float(input())
so_luong = int(input())
# Tính thành tiền rồi định dạng hai chữ số thập phân.
tong = gia * so_luong
print(f"{ten}: {tong:.2f}")
print("So luong: {}".format(so_luong))