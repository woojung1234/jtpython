# 12789 도키도키 간식드리미
# https://www.acmicpc.net/problem/12789
n = int(input())
a = list(map(int, input().split()))
stack = []
cookie = 1

for x in a:
    if x == cookie:
        cookie += 1
    else:
        stack.append(x)
    while stack and stack[-1] == cookie:
        stack.pop()
        cookie += 1
if not stack:
    print("Nice")
else:
   print("Sad")