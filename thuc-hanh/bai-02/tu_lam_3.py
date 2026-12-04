
so_quyen_vo=int(input("so quyen vo: "))
suc_chua_thung=int(input("suc chua cua thung: "))
so_thung_day=so_quyen_vo//suc_chua_thung
so_vo_le=so_quyen_vo%suc_chua_thung
print("so thung day:",so_thung_day,"so vo le:" ,so_vo_le,sep="\n")
if so_vo_le > 0:
    so_thung_them = 1
else:
    so_thung_them = 0
print("so thung can them: ",so_thung_them)



