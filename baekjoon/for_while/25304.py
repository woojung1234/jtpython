# 25304 영수증
# https://www.acmicpc.net/problem/25304

total = int(input())
n = int(input())
i = 0
a = []
b = []
real = 0
for i in range(0,n):
    x, y = map(int, input().split())
    real += x * y

if real == total:
    print("Yes")
else: 
    print("No")