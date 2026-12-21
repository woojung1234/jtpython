# 10870 피보나치 수 5
# https://www.acmicpc.net/problem/10870

n = int(input())

pivo = [0,1]
p = 0
if n == 0:
    print(0)
elif n == 1:
    print(1)
else:
    for i in range(1, n):
        p = pivo[i] + pivo[i-1]
        pivo.append(p)
    print(pivo[-1])
