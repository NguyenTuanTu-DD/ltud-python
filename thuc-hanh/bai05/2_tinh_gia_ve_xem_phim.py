tuoi =int(input())
gia_ve = float(input())

def tinh_gia_ve(tuoi1,gia_goc=80000):
    global gia_ve
    if(tuoi<12):
        gia_ve = gia_ve * 0.5
        return 0.5* gia_goc
    elif tuoi <60:

        return gia_goc
    else:
        gia_ve = gia_ve * 0.7
        return gia_goc * 0.7

print(f"{tinh_gia_ve(tuoi):.0f}")
print(f"{round(gia_ve):.0f}")