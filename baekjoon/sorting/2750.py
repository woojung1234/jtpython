# 2750 수 정렬하기
# https://www.acmicpc.net/problem/2750

n = int(input())
num = []
for _ in range(n):
    num.append(int(input()))
num.sort()
for x in num:
    print(x)