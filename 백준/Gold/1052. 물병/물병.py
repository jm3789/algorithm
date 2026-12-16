N, K  = map(int, input().split())
bitstr = bin(N)[2:]

cnt_1 = bitstr.count("1")

if cnt_1 <= K :
    print(0)
else:  # cnt_1 > K:
    flag = False
    p = len(bitstr)-1
    while p > -1:
        if bitstr[p] == "1":
            cnt_1 -= 1
            if cnt_1 < K:
                break
        p -= 1

    while p > -1:
        if bitstr[p] == "0":
            break
        p -= 1

    # p 지점은 1로 교체, 그 오른쪽 숫자들은 전부 0으로 교체
    if p == -1:
        bitstr = "1" + "0"*len(bitstr)
    else:
        bitstr = bitstr[:p]+"1"+"0"*len(bitstr[p+1:])

    # print(bitstr)
    # print(bin(N)[2:])
    print(int(bitstr, 2) - N)
