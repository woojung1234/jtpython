# 2720 세탁소 사장 동혁
# https://www.acmicpc.net/problem/2720

money = [25,10,5,1]

a = int(input())
for _ in range(a):
    c = int(input())
    result = []
    for coin in money:
        result.append(c//coin)
        c %= coin
    print(*result)
