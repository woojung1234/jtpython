# 3009 네 번째 점
# https://www.acmicpc.net/problem/3009
dots = []
result = []
for i in range(3):
    a = list(map(int, input().split()))
    dots.append(a)
x = []
y = []
for i in range(3):
    x.append(dots[i][0])
    y.append(dots[i][1])

for v in x:
    if x.count(v) == 1:
        result.append(v)
for v in y:
    if y.count(v) == 1:
        result.append(v)

print(*result)