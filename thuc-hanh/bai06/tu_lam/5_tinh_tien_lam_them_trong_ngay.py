def tinh_luong(so_gio,don_gia,he_so_tang_ca = 1.5):
    tong_gio = so_gio
    def tinh_tien_tang_ca(gio_tang_ca):
        return (gio_tang_ca - 8) * he_so_tang_ca * don_gia
    if(so_gio >= 0):
        if(so_gio<=8):
            return so_gio * don_gia, 0, so_gio*don_gia
        else:
            return 8 *don_gia, tinh_tien_tang_ca(so_gio),8 *don_gia+  tinh_tien_tang_ca(so_gio)

so_gio = float(input())
don_gia = float(input())

tinh_luong(so_gio,don_gia)

don_gia_thuong, don_gia_tang_ca, tong_tien = tinh_luong(so_gio,don_gia)

print(f"{don_gia_thuong:.0f}")
print(f"{don_gia_tang_ca:.0f}")
print(f"{tong_tien:.0f}")