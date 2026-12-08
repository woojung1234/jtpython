# 11005 진법 변환 2
# https://www.acmicpc.net/problem/11005

digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
a, b = map(int, input().split())

result = ""
while a > 0:
    result = digits[a%b] + result
    a //= b
print(result)