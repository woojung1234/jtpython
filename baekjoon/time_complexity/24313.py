# 24313 알고리즘 수업 - 점근적 표기 1
# https://www.acmicpc.net/problem/24313

a, b = map(int, input().split())
c = int(input())
d = int(input())
if a*d + b <= c*d and a <= c:
    print(1)
else:
    print(0)