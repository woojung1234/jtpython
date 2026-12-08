# 3003 킹, 퀸, 룩, 비숍, 나이트, 폰
# https://www.acmicpc.net/problem/3003

l = []
c = [1,1,2,2,2,8]
l = list(map(int, input().split()))
result = []
for i in range(6):
    result.append(c[i] - l[i])
print(*result)
