try:
    a = float(input())
    b = float(input())
    c = float(input())
except ValueError:
    print("Cần nhập số")
else:
    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
        if abs(a - b) < 0.0001 and abs(b - c) < 0.0001:
            print("Đều")
        elif abs(a**2 + b**2 - c**2) < 0.0001 or abs(a**2 + c**2 - b**2) < 0.0001 or abs(b**2 + c**2 - a**2) < 0.0001:
            if abs(a - b) < 0.0001 or abs(a - c) < 0.0001 or abs(b - c) < 0.0001:
                print("Vuông cân")
            else:
                print("Vuông")
        elif abs(a - b) < 0.0001 or abs(a - c) < 0.0001 or abs(b - c) < 0.0001:
            print("Cân")
        else:
            print("Thường")
    else:
        print("Không hợp lệ")
