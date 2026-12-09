# 1085 직사각형에서 탈출
# https://www.acmicpc.net/problem/1085

a, b, c, d = map(int, input().split())

x = c - a
y = d - b

result = [a, b, c, d, x, y]
print(min(result))