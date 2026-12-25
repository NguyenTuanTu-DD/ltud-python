

def thong_ke_chu_so(n):
    if(n >= -1):
        if( n == 0):
            return 1, 0

        dem = tong = 0
        while(n!=0):
            tong += n%10
            if(n%2 == 0):
                dem+=1
            n //= 10
        return dem, tong

n = int(input())

dem, tong = thong_ke_chu_so(n)

print(dem)
print(tong)