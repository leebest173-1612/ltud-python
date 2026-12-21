import math
def la_tam_giac(a,b,c):
    if(a+b>c and b+c>a and a+c>b):
        return True 
    else:
        return False
    
def tinh_tam_giac(a,b,c):
    P=a+b+c
    p=P/2
    S=math.sqrt(p*(p-a)*(p-b)*(p-c))
    return P,S

def tinh_chi_phy(chu_vi, dien_tich, gia_rao=50000, gia_co=80000):
    tien_lam_rao=chu_vi*gia_rao
    tien_trong_co=dien_tich*gia_co
    tong_chi_phi=tien_lam_rao+tien_trong_co
    return tien_lam_rao,tien_trong_co,tong_chi_phi

giam_gia=lambda tongchiphi: tongchiphi*0.95



    