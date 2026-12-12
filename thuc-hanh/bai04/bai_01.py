try:
    so = int(input("Nhập số: "))
except ValueError:
    print("Cần nhập số nguyên")
else:
    if so % 2 == 0:
        print("Số chẵn")
    else:
        print("Số lẻ")