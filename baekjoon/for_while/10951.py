# 10951 A+B - 4
# https://www.acmicpc.net/problem/10951


while True:
    try:
        x, y = map(int, input().split())
        print(x + y)
    except EOFError:
        break