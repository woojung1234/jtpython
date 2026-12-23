# 2447 별 찍기 - 10
# https://www.acmicpc.net/problem/2447
def is_blank(i, j):
    while i > 0 or j > 0:
        if i % 3 == 1 and j % 3 == 1:
            return True
        i //= 3
        j //= 3
    return False
n = int(input())
for i in range(n):
    star =[]
    for j in range(n):
        if is_blank(i, j):
            star.append(" ")
        else:
            star.append("*")
    print("".join(star))