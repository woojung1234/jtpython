# 1934 최소공배수
# https://www.acmicpc.net/problem/1934

n = int(input())
num = []
result = []
for _ in range(n):
    ab = list(map(int, input().split()))
    num.append(ab)
for i in range(n):
    maxn = max(num[i])
    minn = min(num[i])
    for j in range(1, maxn + 1):
        #num[i]의 최댓값까지
        if minn * j % maxn == 0:
            print(minn * j)
            break