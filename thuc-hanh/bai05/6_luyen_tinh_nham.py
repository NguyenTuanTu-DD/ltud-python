import random
def tao_cau_hoi(can_duoi=20, can_tren=50):
    so1 = random.randint(can_duoi, can_tren)
    so2 = random.randint(can_duoi, can_tren)
    tong = so1 + so2
    return so1, so2, tong
def cham_cau_tra_loi(tra_loi, dap_an, diem_dung=10):
    if tra_loi == dap_an:
        return diem_dung
    else:
        return 0
so1, so2, tong = tao_cau_hoi()
print(so1, " + ",so2," = ?")
tra_loi = int(input())
diem = cham_cau_tra_loi(tra_loi, tong)
if diem > 0:
    print("Chính xác!")
else:
    print("Chưa đúng. Đáp án là" , tong)
print(f"Điểm: " , diem)