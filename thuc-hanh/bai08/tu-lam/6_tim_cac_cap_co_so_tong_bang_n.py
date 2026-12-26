n = int(input())
if(0<=n<=20):
    i = n
    dem = 0
    while(i >= 0):
        j = 1
        while(j < i):
            if(i + j == n):
                print(j , i , sep=" ")
                dem+=1
            j+=1
        i-=1
    if(dem==0):
      print("Không có")
else:
        print("Số không hợp lệ!")

