try:
    nam=int(input("nhap nam so nguyen: "))
except ValueError:
    print("can nhap nam so nguyen")
else:
    if nam>0 and nam%400==0 or nam%4==0 and nam%100!=0:
            print("nam nhuan")
    elif(nam%400!=0 and nam>0):
            print("nam ko nhuan")
    else:
            print("nam ko hop le")
        