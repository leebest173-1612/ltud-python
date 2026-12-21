import math
a=float(input("nhap diem so 1:"))
b=float(input("nhap diem so 2:"))
c=float(input("nhap diem so 3:"))


def tinh_diem_trung_binh(diem_1:float,diem_2:float,diem_3:float):
    diemtrungbinh= (diem_1+diem_2+diem_3)/3
    if(diemtrungbinh>=5):
        return True
    else:
        return False

def du_dieu_kien(diem_1: float,diem_2:float,diem_3:float):
   return tinh_diem_trung_binh(diem_1,diem_2,diem_3)

diemtrungbinh= (a+b+c)/3
if(du_dieu_kien(a,b,c)==True):
    print(round(diemtrungbinh,2))
    print("DAT")
else:
     print(round(diemtrungbinh,2))
     print("CHUA DAT")
