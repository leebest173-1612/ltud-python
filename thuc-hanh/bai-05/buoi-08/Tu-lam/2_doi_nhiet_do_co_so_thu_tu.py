n =int(input("nhap n: "))
for i,v in enumerate(map(lambda C : C*9/5+32 ,[0,5,10,15]),1):
    print(i,v)