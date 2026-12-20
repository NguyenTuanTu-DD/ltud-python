a = int(input())
b = int(input())

ket_qua = lambda a, b: a / b * 100 if a < b else 100

print(f"{ket_qua(a, b):.2f}%")