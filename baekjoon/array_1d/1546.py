# 1546 평균
# https://www.acmicpc.net/problem/1546

a = int(input())
total = 0
i = 0
l = list(map(int, input().split()))
m = max(l)
for i in range(a):
    total += l[i]/m * 100
avg = total / a
print(avg)