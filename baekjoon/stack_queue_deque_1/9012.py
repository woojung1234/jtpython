# 9012 괄호
# https://www.acmicpc.net/problem/9012

import sys
input = sys.stdin.readline

n = int(input())

for _ in range(n):
    stack = []
    a = input()
    ok = True
    for i in range(len(a)):
        if a[i] == "(":
            stack.append(a[i])
        elif a[i] == ")" and stack:
            stack.pop()
        elif a[i] == ")" and not stack:
            ok = False
            break

    if ok and not stack:
        print("YES")
    else:
        print("NO")