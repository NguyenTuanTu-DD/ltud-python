dem = 0
tb = 0
while(True):
    n = int(input("Nhập số (-1 để kết thúc): "))
    if n == -1:
        break
    elif( 0 <= n <= 10):
        dem+=1
        tb = (tb + n) / dem 

if dem == 0:
    print(0 ,"Không có",sep="\n")
else:
    print(dem , f"{tb :.2f}", sep="\n")