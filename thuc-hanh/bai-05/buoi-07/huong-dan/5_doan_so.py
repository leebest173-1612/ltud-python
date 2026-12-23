import random as rd
bi_mat=rd.randint(1,20)
dem = 0
while True:
    doan = int(input())
    dem += 1
    if doan < bi_mat:
        print("Nho hon")
    elif doan > bi_mat:
        print("Lon hon")
    else:
        print("Dung", dem)
        break