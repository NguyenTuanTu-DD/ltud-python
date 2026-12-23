a = int(input())
b = int(input())
i = 0

if(a and b) > 0:
    while(True):
        i += 1
        if(i%a == 0 and i % b == 0):
            print(i)
            break
