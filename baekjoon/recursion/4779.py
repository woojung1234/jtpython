# 4779 칸토어 집합
# https://www.acmicpc.net/problem/4779

import sys
a = []
def cantor(n):
    if n == 0:
        return "-"
    small = cantor(n-1)
    return small + " " * (3 ** (n-1)) + small
    
for line in sys.stdin:
    n = int(line)
    print(cantor(n))