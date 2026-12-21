import math

def la_so_chinh_phuong(n):
    so = math.sqrt(n)
    if(math.ceil(so)**2 == n):
        return True
    else:
        return False



def la_so_nguyen_to(n):
    if (n <= 2 and n>=100):
        return False
    else:
        if(n==2 or n == 3 or n==5 or n ==7):
            return True
        elif((n%2 or n%3 or n%5 or n%7) == 0):
            return True
        else:
            return False
        

so = int(input())

print(la_so_chinh_phuong(so))

print(la_so_nguyen_to(so))