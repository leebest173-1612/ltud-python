email = input().strip()
i = email.find("@")
# Chỉ lấy tên miền nếu có dữ liệu ở cả hai phía.
if 0 < i < len(email) - 1:
    print(email[i + 1:].lower())
else:
    print("Khong hop le")