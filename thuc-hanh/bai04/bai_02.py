try:
    tuoi = int(input("Nhập tuổi: "))
except ValueError:
    print("Cần nhập số nguyên")
else:
    if tuoi > 18:
        print("Người trưởng thành")
    elif tuoi >= 0:
        print("Người chưa trưởng thành")
    else:
        print("Tuổi không hợp lệ")