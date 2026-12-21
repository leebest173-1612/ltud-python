import random
choice=input("keo,bua,bao, hay chon 1: ")
if(choice!='keo' and choice!='bua' and choice!='bao'):
    print("khong hop le")
    exit()
else:
    def may_chon():
        return random.choice(['keo','bua','bao'])
    def xac_dinh_ket_qua(nguoi, may):
        if nguoi == may:
            return "Hoa"
        elif (
        (nguoi == "keo" and may == "bao")
            or (nguoi == "bua" and may == "keo")
            or (nguoi == "bao" and may == "bua")
            ):
            return "Nguoi thang"
        else:
            return "May thang"
may=may_chon()
print("may chon",may)
print(xac_dinh_ket_qua(choice,may))
print("nguoi chon",choice)    
    
