nam = int(input("nhap nam: "))
nhuan = (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0)
if(nam<1):
    print("Năm không hợp lệ")
elif (nhuan):
    print("Năm nhuận")
else:
    print("Không nhuận")