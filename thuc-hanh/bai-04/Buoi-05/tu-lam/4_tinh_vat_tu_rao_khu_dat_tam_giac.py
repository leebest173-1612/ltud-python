import math
canh1=float(input("nhap do dai canh 1:"))
canh2=float(input("nhap do dai canh 2:"))
canh3=float(input("nhap do dai canh 3:"))
def la_tam_giac(a,b,c):
    if(a>0 and b>0 and c>0 and a+b>c and b+c>a and a+c>b):
        return True;
    else:   
           return False
           print( "ko phai tam giac")
def tinh_so_cuon(chu_vi,do_dai_cuon=10):
        so_cuon_can_mua=math.ceil(chu_vi/do_dai_cuon)
        return so_cuon_can_mua
def tinh_khu_dat(a,b,c):
        chu_vi=a+b+c
        p=chu_vi/2
        dien_tich=math.sqrt(p*(p-a)*(p-b)*(p-c))
        return chu_vi,dien_tich
if(la_tam_giac(canh1,canh2,canh3)==True):
    cv,s=tinh_khu_dat(canh1,canh2,canh3)
    so_cuon=tinh_so_cuon(cv,do_dai_cuon=10)
    print(cv)
    print(s)
    print(so_cuon)
else:
      print("Khong phai tam giac, khong the tinh!")

 


