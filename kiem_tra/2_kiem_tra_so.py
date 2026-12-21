import math
def la_so_chinh_phuong(n):
   
    if (math.sqrt(n)==math.floor(math.sqrt(n))):
        return True
    else:
        return False
def la_so_nguyen_to(n):
    kq=False
    if(n>1 and n<101):
        if(n==2 or n==3 or n==5 or n==7):
            kq=True
        elif(n%2==0 or n%5==0 or n%5==0 or n%7==0 ):
            kq= False
        else:
            kq= True
        return kq
    else:
        return kq
    

n=int(input("nhap 1 so nguyen n: "))
print(la_so_chinh_phuong(n))
print(la_so_nguyen_to(n))