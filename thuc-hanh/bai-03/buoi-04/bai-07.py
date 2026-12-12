
    # 1. Nhập 3 chuỗi
ten = input("Nhập tên người dùng: ").strip()
loai_tk = input("Nhập loại tài khoản (qtv / thanh vien): ").strip().lower()
da_tra_phi = input("Đã trả phí chưa? (co / khong): ").strip().lower()

if not ten or not loai_tk or not da_tra_phi:
             raise ValueError("Không được để trống chuỗi nào!")
if loai_tk not in ("qtv", "thanh vien"):
            raise ValueError("Loại tài khoản chỉ nhận 'qtv' hoặc 'thanh vien'!")
if da_tra_phi not in ("co", "khong"):
         raise ValueError("Trạng thái trả phí chỉ nhận 'co' hoặc 'khong'!")
else:
    # 2. Chỉ chạy khi phần try ở trên không phát sinh lỗi
    if loai_tk == "qtv" or da_tra_phi == "co":
        print(f"Chào {ten} -> CHO PHÉP TRUY CẬP.")
    else :
        print(f"{ten} không phải QTV và chưa trả phí -> TỪ CHỐI TRUY CẬP.")