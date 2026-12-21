import math
try:
    n=int(input("nhap so nguyen 3 chu so: "))
except ValueError:
    print("DU LIEU KO HOP LE")
else:
    if(n>99 and n<=1000):
        hangtram=n//100
        hangchuc=n//10%10
        hangdonvi=n%10
        tong3chuso=hangdonvi+hangchuc+hangtram
        sodaonguoc=hangdonvi*100+hangchuc*10+hangtram
        print(sodaonguoc)
        print(tong3chuso)
        print(n==sodaonguoc)
        print(n==(math.pow(hangtram,3)+math.pow(hangchuc,3)+math.pow(hangdonvi,3)))
    else:
        print("DU LIEU KO HOP LE")
