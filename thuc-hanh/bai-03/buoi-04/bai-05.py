try:
    a = float(input())
    b = float(input())
    c = float(input())
except ValueError:
    print("can nhap so ")
else:

    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
            print("hop le")
    else :
         print("ko hop le")
    