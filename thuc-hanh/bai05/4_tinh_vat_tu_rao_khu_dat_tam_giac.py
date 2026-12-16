import math

def is_triangle(a: float, b: float, c: float):
    if a + b > c and a + c > b and b + c > a and a > 0 and b > 0 and c > 0:
        return True
    else:
        return False

def tinh_khu_dat_abc(a: float, b: float, c: float):
    global chu_vi, dien_tich
    chu_vi = a + b + c
    p = chu_vi / 2
    dien_tich = math.sqrt(p * (p - a) * (p - b) * (p - c))
    

def tinh_so_cuon(chuvi,do_dai,cuon=10):
    if chuvi % 10 == 0:
        return chuvi // 10
    else:
        return math.ceil(chuvi / 10)



a = float(input("Nhập cạnh a: "))
b = float(input("Nhập cạnh b: "))
c = float(input("Nhập cạnh c: "))
if is_triangle(a, b, c):
    chu_vi, dien_tich = 0, 0
    tinh_khu_dat_abc(a, b, c)
    print(f"Chu vi tam giác: {chu_vi:.2f}")
    print(f"Diện tích tam giác: {dien_tich:.2f}")
    print(f"Số cuộn vật tư cần thiết: {tinh_so_cuon(chu_vi, 10)}")
else:
    print("Không phải là tam giác!")