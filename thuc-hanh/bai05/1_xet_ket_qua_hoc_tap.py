import math

ktra1 = float(input())
ktra2 = float(input())
ktra3 = float(input())


def kiemTra(bai1: float,bai2: float,bai3: float):
    return (bai1+bai2+bai3)/3

def du_dieu_kien(diem1,diem2,diem3):
    if kiemTra > 5:
        return 1
    else:
        return 0


if(ktra1 or ktra2 or ktra3) < 3 and du_dieu_kien:
    print(round(kiemTra(ktra1,ktra2,ktra3),2))
    print("Chưa đạt")
else:
    print(round(kiemTra(ktra1,ktra2,ktra3),2))
    print("Đạt")

