diem = int(input())
if(diem<0 or diem > 100):
    print("Điểm không hợp lệ")
elif(diem<49.9):
    print("Yếu")
elif(diem<=80):
    print("Giỏi")
else:
    print("Xuất xắc")