try:
   diem = float(input("nhap diem so thuc theo thang 100: "))
except ValueError:
    print("can nhap diem")
else:
    if(diem<0 or diem>100):
        print("Điểm không hợp lệ")  
    elif (diem<=100 and diem>=90):
        print("Xuất sắc")
    elif(diem>=80):
        print("Giỏi")
    elif(diem>=70):
        print("Khá")
    elif(diem>=50):
        print("Trung bình")
    elif(diem>0 and diem<50):
        print("Yếu")
    else:
        print("diem ko hop le")
        