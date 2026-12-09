# 9063 대지
# https://www.acmicpc.net/problem/9063

a = int(input())
dots = []
for i in range(a):
    
    dot = list(map(int, input().split()))
    dots.append(dot)
x = []
y = []
for j in range(a):
    x.append(dots[j][0])
    y.append(dots[j][1])

result = (max(x) - min(x)) * (max(y) - min(y))
print(result)