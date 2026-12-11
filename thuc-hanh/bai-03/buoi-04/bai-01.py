try:
    so=int(input("nhap so nguyen: "))
except ValueError:
    print("can nhap so nguyen")
else:
    if so>0:
        if so%2==0:
            print("DAY LA SO CHAN")
        elif (so%2!=0):
            print("DAY LA SO LE")
    else:
            print("so ko hop le")
        