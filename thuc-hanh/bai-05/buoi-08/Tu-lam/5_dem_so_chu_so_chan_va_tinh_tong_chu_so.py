def thong_ke_chu_so(n):
    if n == 0:
        return 1, 0

    chu_so_chan = 0
    tong = 0
    while n > 0:
        digit = n % 10
        if digit % 2 == 0:
            chu_so_chan += 1
        tong += digit
        n //= 10

    return chu_so_chan, tong


n = int(input("nhap n: "))
chan, tong = thong_ke_chu_so(n)
print(chan)
print(tong)