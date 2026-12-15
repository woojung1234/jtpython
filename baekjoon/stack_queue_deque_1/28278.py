# 28278 스택 2
# https://www.acmicpc.net/problem/28278

import sys
input = sys.stdin.readline

n = int(input())
orders = []
for _ in range(n):
    orders.append(list(map(int, input().split())))

stack = []
for i in range(n):
    if orders[i][0] == 1:
        stack.append(orders[i][1])
    elif orders[i][0] == 2:
        if stack:
            print(stack.pop())
        else:
            print(-1)
    elif orders[i][0] == 3:
        print(len(stack))
    elif orders[i][0] == 4:
        if stack:
            print(0)
        else:
            print(1)
    elif orders[i][0] == 5:
        if stack:
            print(stack[-1])
        else:
            print(-1)

