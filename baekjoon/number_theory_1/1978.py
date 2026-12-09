# 1978 소수 찾기
# https://www.acmicpc.net/problem/1978

a = int(input())
only = list(map(int, input().split()))
cnt = 0
for i in range(a):
    n = only[i]
    factor = []
    for j in range(1, n+1):
        if n % j == 0:
            factor.append(j)
    
    if len(factor) == 2:
        cnt += 1
print(cnt)