import random

def may_chon():
    return random.choice(["Kéo", "Búa", "Bao"])

def xac_dinh_ket_qua(nguoi_chon, may):
    if nguoi_chon not in ["Kéo", "Búa", "Bao"]:
        return "Không hợp lệ!"
    if nguoi_chon == may:
        return "Hòa!"
    elif (nguoi_chon == "Kéo" and may == "Bao") or (nguoi_chon == "Búa" and may == "Kéo") or (nguoi_chon == "Bao" and may == "Búa"):
        return "Thắng!"
    else:
        return "Thua!"

nguoi_chon = input("Chọn Kéo, Búa hoặc Bao: ")
may = may_chon()
print(f"Máy chọn: {may}")
print(xac_dinh_ket_qua(nguoi_chon, may))