da_hoc = int(input("nhap so mon da hoc: "))
muc_tieu = int(input("nhap muc tieu: "))

ty_le = lambda phut_hoc, phut_muc_tieu: min(100, (phut_hoc / phut_muc_tieu) * 100)
print(f"{ty_le(da_hoc, muc_tieu):.2f}%")