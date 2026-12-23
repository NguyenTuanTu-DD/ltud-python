so_tien_muc_tieu = int(input())
so_tien_gui_co_dinh_moi_thang = int(input())
so_thang = 0
tong_tien = 0
while(True):
    so_thang +=1
    tong_tien = so_thang * so_tien_gui_co_dinh_moi_thang
    if(tong_tien >= so_tien_muc_tieu):
        break

print(so_thang, tong_tien, sep ="\n")
