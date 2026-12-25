muc_tieu = int(input())
n = int(input())
khoang_cach = lon_nhat= 100
for i in range(1 ,n+1):
    n = int(input())
    khoang_cach = abs(muc_tieu-n)
    if  lon_nhat > khoang_cach:
        lon_nhat = khoang_cach
        

print(muc_tieu - lon_nhat)
print(lon_nhat)
