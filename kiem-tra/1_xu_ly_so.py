import math

try:
    so = int(input("Nhập vào 1 số nguyên dương: "))
except ValueError:
    print("Dữ liệu không hợp lệ")
else:
    if so < 100:
        print("Dữ liệu không hợp lệ")
    else:
        luu_so = so
        tram = so // 100
        so %=100
        chuc = so//10
        don_vi = so%10
        so_dao_nguoc = don_vi * 100 + chuc*10 + tram


        so_Armstrong = tram **3+ chuc**3 + don_vi**3
        print(so_dao_nguoc)
        print("Tổng ba chữ số: ", tram + chuc + don_vi)
       
        print("True" if so_dao_nguoc == luu_so else "False")
        print("True" if so_Armstrong == luu_so else "False")
