gio = int(input("nhap so gio nguyen: "))
if(gio<0):
    print("Số giờ không hợp lệ")
elif(gio>=1 and gio<=2):
    luong=5000
else:
    tang_ca=gio//2
    if(gio>=5 and gio%2!=0):
        tang_ca=gio//2+1

luong=5000+tang_ca*2000

print(luong)