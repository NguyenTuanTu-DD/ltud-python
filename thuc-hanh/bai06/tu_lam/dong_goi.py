SUC_CHUA_MAC_DINH = 6
import math

def tinh_dong_goi(so_banh,suc_chua = SUC_CHUA_MAC_DINH ):
    if so_banh > 0:
        return 6 - so_banh % 6 if(so_banh%6!=0) else 0,math.ceil(so_banh / 6) 
    else:
        return 0,0


if __name__ == "__main__":
    print(tinh_dong_goi(20))