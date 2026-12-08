# 2675 문자열 반복
# https://www.acmicpc.net/problem/2675

a = int(input())
l = []
k = []
for i in range(a):
    x, y = map(str, input().split())
    l.append(int(x))
    k.append(y)

for i in range(a):
    result = ""
    for j in k[i]:
        result += j * l[i]
    print(result)

