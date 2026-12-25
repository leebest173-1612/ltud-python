n =int(input("nhap n: "))

def thong_ke_chu_so(n):
    chu_so_chan=0
    tong=0
    while(n>0):
        sodu=n%10
        chu_so_chan+=1
        tong+=sodu
        n/=10


    return chu_so_chan,tong


so,tong=thong_ke_chu_so(n)
print(so)
print(tong)