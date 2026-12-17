# 1010 다리 놓기
# https://www.acmicpc.net/problem/1010

n = int(input())
for i in range(n):
    result = 1
    a, b = map(int, input().split())
    for j in range(a):
        result *= b - j
    for k in range(1, a+1):
        result //= k
    print(result)