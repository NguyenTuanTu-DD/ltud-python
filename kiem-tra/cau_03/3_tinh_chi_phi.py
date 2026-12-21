import hinh_hoc

a = float(input())
b = float(input())
c = float(input())

if hinh_hoc.la_hinh_thang_can(a,b,c) == False:
    print("Không hợp lệ!")
else:
    chu_vi, dien_tich = hinh_hoc.tinh_hinh_thang_can(a,b,c)
    print(f"{chu_vi:.2f}")
    print(f"{dien_tich:.2f}")
    print(f"{hinh_hoc.tinh_chi_phi(chu_vi,dien_tich):.0f}")
    print(f"{hinh_hoc.giam_gia():.0f}")