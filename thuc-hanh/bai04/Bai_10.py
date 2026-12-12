try:
    tuoi_nhap = input()
    tuoi = int(tuoi_nhap)
except ValueError:
    print("Cần nhập số nguyên")
else:
    if tuoi >= 0:
        print(f"Chào bạn, bạn {tuoi} tuổi!")
    else:
        print("Tuổi không hợp lệ")

