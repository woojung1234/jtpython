# 1269 대칭 차집합
# https://www.acmicpc.net/problem/1269
import sys
input = sys.stdin.readline

n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
a = set(a)
b = set(b)
ab = a - b
ba = b - a
print(len(ab) + len(ba))