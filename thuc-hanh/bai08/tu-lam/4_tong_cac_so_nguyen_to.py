import math

n = int(input())

def la_so_nguyen_to(n):
    if n < 2:
        return False

    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False

    return True

dem = tong = 0
for i in range(1, n + 1):
    if la_so_nguyen_to(i):
        dem+= 1
        tong += i

print(dem)
print(tong)