try:
    tuoi=int(input("nhap tuoi so nguyen: "))
except ValueError:
    print("can nhap tuoi so nguyen")
else:
    if tuoi>17:
            print("Truong Thanh")
    elif(tuoi<17 and tuoi>0):
            print("Chua Truong Thanh")
    else:
            print("so ko hop le")
        