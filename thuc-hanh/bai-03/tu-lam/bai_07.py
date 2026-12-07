tuoi = int(input("nhap so tuoi: "))
if(tuoi<0):
    print("Tuổi không hợp lệ")
elif(tuoi>=0 or tuoi>=65):
    print("Vé ưu tiên")
else:
    print("Vé thường")