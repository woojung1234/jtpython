# 2745 진법 변환
# https://www.acmicpc.net/problem/2745
digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
a, b = map(str, input().split())
b = int(b)
result = 0
for i in range(len(a)):
    result += digits.index(a[i]) * b**(len(a)-i-1)
print(result)