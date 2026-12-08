# 10871 X보다 작은 수
# https://www.acmicpc.net/problem/10871

n, x = map(int, input().split())
l = list(map(int, input().split()))
result = []
for i in range(0, n):
    if(l[i] < x):
        result.append(l[i])
print(*result)