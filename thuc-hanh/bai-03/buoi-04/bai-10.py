try:
    tuoi_nhap = input()
    tuoi = int(tuoi_nhap)
    
except ValueError:
    print("can nhap so nguyen: ")
else:
    if(tuoi>0):
        print(f"Chào bạn, bạn {tuoi} tuổi!")
    else:
        print("tuoi ko hop le")
