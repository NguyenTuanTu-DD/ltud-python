import math
ktra1 = float(input())
ktra2 = float(input())
ktra3 = float(input())
def kiemTra(bai1: float,bai2: float,bai3: float):
    return (bai1+bai2+bai3)/3
def du_dieu_kien(diem1,diem2,diem3):
    if kiemTra(diem1,diem2,diem3) >= 5:
        return True
    else:
        return False
if ktra1 < 3 or ktra2 < 3 or ktra3 < 3 or not du_dieu_kien(ktra1,ktra2,ktra3):
    print(f"{kiemTra(ktra1,ktra2,ktra3):.2f}")
    print("Chưa đạt")
else:
    print(f"{kiemTra(ktra1,ktra2,ktra3):.2f}")
    print("Đạt")

