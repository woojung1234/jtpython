# 1193 분수찾기
# https://www.acmicpc.net/problem/1193

a = int(input())

b = 1
while a > b:
    a -= b
    b += 1
if b % 2 == 0:
    print(f"{a}/{b + 1 - a}")
else:
    print(f"{b + 1 - a}/{a}")