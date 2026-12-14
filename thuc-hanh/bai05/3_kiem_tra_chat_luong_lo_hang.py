tong_san_pham = int(input())
san_pham_hong = int(input())
so_san_pham_dat = 0
ty_le_loi = 0.0
def phan_tich_hang(tong_so,so_loi):
    global so_san_pham_dat, ty_le_loi
    if so_loi*1.0/tong_so > 0.05:
        so_san_pham_dat= tong_so - so_loi
        ty_le_loi = so_loi*1.0/tong_so
        return False
    else:
        so_san_pham_dat= tong_so - so_loi
        ty_le_loi = so_loi*1.0/tong_so
        return True
phan_tich_hang(tong_san_pham,san_pham_hong)
print(f"{so_san_pham_dat}")
print(f"{ty_le_loi:.2%}")
print("Đạt yêu cầu" if phan_tich_hang(tong_san_pham,san_pham_hong) else "Không đạt yêu cầu")