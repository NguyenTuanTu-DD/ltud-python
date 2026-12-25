n = int(input())

kq = lambda i: i * 9/5 + 32

if 0 < n < 21:
    ds = map(kq, range(0, n * 5 , 5))

    for stt, nhiet_do in enumerate(ds, start=1):
        print(stt, nhiet_do)