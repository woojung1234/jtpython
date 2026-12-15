# 10816 숫자 카드 2
# https://www.acmicpc.net/problem/10816

import sys
input = sys.stdin.readline

n = int(input())
intlist = list(map(int,input().split()))
m = int(input())
result = list(map(int, input().split()))
count = {}
for x in intlist:
    if x in count:
        count[x] += 1
    else:
        count[x] = 1
result2 = []
for x in result:
    result2.append(count.get(x, 0))  
print(*result2)