try:
    nam = int(input("Nhập năm: "))
except ValueError:
    print("Cần nhập số nguyên")
else:
    if nam < 1:
        print("Năm không hợp lệ")
    elif nam % 4 == 0 and nam % 100 != 0 or nam % 400 == 0:
        print("Năm nhuận")
    else:
        print("Năm không nhuận")