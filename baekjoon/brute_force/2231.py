# 2231 분해합
# https://www.acmicpc.net/problem/2231

n = input()
i = len(n)
n = int(n)
m = []
for j in range(n):
    k = str(n-j)
    total = 0
    for l in k:
        total += int(l)
    total += int(k)
    if total == n:
        m.append(int(k))
if len(m) == 0:
    print(0)
else:    
    print(min(m))
# n - m - m의 i의 자리 - m의 i-1의 자리 - m의 i-2의 자리....
# - m의 1의 자리 = 0
