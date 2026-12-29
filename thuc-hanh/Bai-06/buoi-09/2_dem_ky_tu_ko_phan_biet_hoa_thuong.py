cau = input().lower()
ky_tu = input().lower()
dem = 0
for c in cau:
    # Chỉ tăng đếm khi ký tự trùng với yêu cầu.
    if c == ky_tu:
        dem += 1
print(dem)