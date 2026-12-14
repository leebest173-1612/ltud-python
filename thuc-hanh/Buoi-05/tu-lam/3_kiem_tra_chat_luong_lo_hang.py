try:
    tong_so=int(input("nhap tong so san pham:"))
    so_loi=int(input("nhap so hang bi loi:"))
except ValueError:
    print("nhap sai gia tri,phai la so nguyen")
else:
    def phan_tich_lo_hang(tong_so,so_loi):
        so_san_pham_dat = tong_so-so_loi
        ty_le_loi=so_loi*100/tong_so
        KQ=ty_le_loi<=5
        return so_san_pham_dat,ty_le_loi,KQ

    spdat,tyleloi,kq=phan_tich_lo_hang(tong_so,so_loi)
    print(spdat)
    print(tyleloi,"%")
    if(kq==True):
        print("dat yeu cau!!!")
    else:
        print("chua dat yeu cau!!!")