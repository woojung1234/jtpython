# 18258 큐 2
# https://www.acmicpc.net/problem/18258
import sys
input = sys.stdin.readline
from collections import deque
q = deque()
n = int(input())
orders = []
for i in range(n):
    order = list(input().split())
    orders.append(order)
    if orders[i][0] == "push":
        q.append(orders[i][1])
    elif orders[i][0] == "pop":
        if q:
            print(q.popleft())
        else:
            print(-1)
    elif orders[i][0] == "size":
        print(len(q))
    elif orders[i][0] == "empty":
        if q:
            print(0)
        else:
            print(1)
    elif orders[i][0] == "front":
        if q:
            print(q[0])
        else:
            print(-1)
    elif orders[i][0] == "back":
        if q:
            print(q[-1])
        else:
            print(-1)

