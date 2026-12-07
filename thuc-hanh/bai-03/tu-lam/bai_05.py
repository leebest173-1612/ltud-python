tien_hang = int(input("nhap tien hang nguyen ko am: "))
while tien_hang<0:
    tien_hang = int(input("ban da nhap sai,nhap tien hang nguyen ko am: "))

phi=0 if(tien_hang>=200000) else 15000
tong_tien=tien_hang+phi
print(tong_tien)
print(phi)