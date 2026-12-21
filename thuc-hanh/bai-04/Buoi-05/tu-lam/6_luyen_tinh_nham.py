import random
def tao_cau_hoi(can_duoi=1, can_tren=20):
    so_thu_nhat = random.randint(can_duoi, can_tren)
    so_thu_hai = random.randint(can_duoi, can_tren)
    tong = so_thu_nhat + so_thu_hai
    return so_thu_nhat, so_thu_hai, tong
def cham_cau_tra_loi(tra_loi, dap_an, diem_dung=10):
    if tra_loi == dap_an:
        return diem_dung
    return 0
print("=== Lượt 1 (Mặc định: 1..20, 10 điểm) ===")
a, b, dap_an = tao_cau_hoi()
print(f"Tính: {a} + {b} = ?")
tra_loi = int(input())
diem = cham_cau_tra_loi(tra_loi, dap_an)
if diem > 0:
    print("Chính xác!")
else:
    print(f"Chưa đúng. Đáp án là {dap_an}.")
print(f"Điểm: {diem}\n")
print("=== Lượt 2 (Tùy chỉnh: 20..50, 20 điểm) ===")
a2, b2, dap_an2 = tao_cau_hoi(20, 50)
print(f"Tính: {a2} + {b2} = ?")
tra_loi2 = int(input())
diem2 = cham_cau_tra_loi(tra_loi2, dap_an2, 20)
if diem2 > 0:
    print("Chính xác!")
else:
    print(f"Chưa đúng. Đáp án là {dap_an2}.")
print(f"Điểm: {diem2}")

