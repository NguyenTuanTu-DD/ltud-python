try:
    thanh_vien = input("Bạn có phải là thành viên không?: ") == "True"
    tra_phi = input("Bạn có trả phí không?: ") == "True"
    quan_tri_vien = input("Bạn có phải là quản trị viên không?: ") == "True"

except Exception:
    print("Dữ liệu không hợp lệ")
else:
    if (thanh_vien and tra_phi) or quan_tri_vien:
        print("Truy cập được phép")
    else:
        print("Không được phép truy cập")