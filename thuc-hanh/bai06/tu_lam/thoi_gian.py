def tach_gio_phut(tong_phut):
    if(tong_phut > 0):
            if(tong_phut >= 60):
                 return tong_phut // 60, tong_phut%60
            else:
                 return 0, tong_phut
    else:
        return 0

