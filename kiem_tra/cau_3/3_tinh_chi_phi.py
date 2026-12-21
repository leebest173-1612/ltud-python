import hinh_hoc
try:
    a=float(input("nhap canh 1: "))
    b=float(input("nhap canh 2: "))
    c=float(input("nhap canh 3: "))
except ValueError:
    print("DU LIEU KO HOP LE")
else:
    if(hinh_hoc.la_tam_giac):
        hinh_hoc.tinh_tam_giac(a,b,c)
        P,S=hinh_hoc.tinh_tam_giac(a,b,c)
        rao,co,total=hinh_hoc.tinh_chi_phy(P,S,gia_rao=50000,gia_co=80000)
        print(f"chu vi {P}------dien tich {S}------tong chi phi truoc giam {total}")
                
       
    else:
        exit()