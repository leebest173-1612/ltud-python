def la_nguyen_to(n):
    if n < 2:
        return 0

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

def tong_prime(n):
     tong=0
     soluong=0
     for i in range (2,n+1):
            if(la_nguyen_to(i)):
                tong+=i
                soluong+=1
     return tong,soluong      


n= int(input("nhap so luong phan tu N: "))
tong,soluong=tong_prime(n)

print(soluong)
print(tong)