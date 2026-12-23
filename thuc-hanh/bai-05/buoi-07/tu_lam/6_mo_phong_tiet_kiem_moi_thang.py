muc_tieu = int(input("muc tieu cua ban: "))
moi_thang = int(input("so tien moi thang: "))

so_tien = 0
thang = 0

while so_tien < muc_tieu:
    so_tien += moi_thang
    thang += 1

print(thang)
print(so_tien)