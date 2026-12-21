import math

tong_chi_phi = 0
def la_hinh_thang_can(a,b,c):
    if(a>b>0 and c>(a-b)/2):
        return True
    return False

def tinh_hinh_thang_can(a:float,b:float,c:float):
    p = a + b + 2*c
    h = math.sqrt(c**2 - ((a-b)/2)**2)
    s =(a+b) * float(h) /2
    return p,s

def tinh_chi_phi(chu_vi,dien_tich,gia_vien=40000,gia_gach = 90000):
    global tong_chi_phi 
    tong_chi_phi = chu_vi * gia_vien + dien_tich * gia_gach
    return tong_chi_phi

giam_gia = lambda : tong_chi_phi * 0.9