# 4949 균형잡힌 세상
# https://www.acmicpc.net/problem/4949
open = ["[", "("]
close = ["]", ")"]

while True:
    a = input()
    if a == ".":
        break
    stack = []
    ok = True
    for i in range(len(a)):
        if a[i] in open:
            stack.append(a[i])
        elif a[i] in close:
            if not stack:
                ok = False
                break
            elif a[i] == close[0] and stack[-1] == open[0]:
                stack.pop()
            elif a[i] == close[1] and stack[-1] == open[1]:
                stack.pop()
            else:
                ok = False
                break
        elif a[i] in close and not stack:
            print("no")
        
    if ok and not stack:
        print("yes")
    else:
        print("no")
    