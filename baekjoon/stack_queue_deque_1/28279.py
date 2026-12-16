# 28279 덱 2
# https://www.acmicpc.net/problem/28279
import sys
input = sys.stdin.readline
n = int(input())
from collections import deque
q = deque()
for i in range(n):
    order = list(input().split())
    if order[0] == "1":
        q.appendleft(order[1])
    elif order[0] == "2":
        q.append(order[1])
    elif order[0] == "3":
        if q:
            print(q.popleft())
        else:
            print(-1)
    elif order[0] == "4":
        if q:
            print(q.pop())
        else:
            print(-1)
    elif order[0] == "5":
        print(len(q))
    elif order[0] == "6":
        if not q:
            print(1)
        else:
            print(0)
    elif order[0] == "7":
        if q:
            print(q[0])
        else:
            print(-1)
    elif order[0] == "8":
        if q:
            print(q[-1])
        else:
            print(-1)