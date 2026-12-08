# 2444 별 찍기 - 7
# https://www.acmicpc.net/problem/2444

a = int(input())
star = []
i = 0
result = []
for i in range(a):
    print(" " * (a-1-i) + "*" * (2*i+1))
for i in range(a-2, -1, -1):
    print(" " * (a-1-i) + "*" * (2*i+1))

