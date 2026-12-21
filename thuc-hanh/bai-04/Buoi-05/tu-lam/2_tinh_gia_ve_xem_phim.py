GIA_GOC=80000

tuoi=int(input("nhap tuoi nguyen ko am:"))



def tinh_gia_ve(tuoi,GIA_GOC=80000):
    if(tuoi<12):
        return GIA_GOC*0.5
    elif (tuoi>59):
        return GIA_GOC*0.7
    else:
        return GIA_GOC
gia_goc_khac=int(input("gia goc khac:"))
def tinh_gia_ve_moi(tuoi,gia_goc_khac):
    if(tuoi<12):
        return gia_goc_khac/2
    elif (tuoi>59):
        return gia_goc_khac*0.7
    else:
        return gia_goc_khac
    
print(round(tinh_gia_ve(tuoi=tuoi,GIA_GOC=GIA_GOC)))
print(round(tinh_gia_ve_moi(tuoi=tuoi,gia_goc_khac=gia_goc_khac)))