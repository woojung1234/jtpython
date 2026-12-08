# 10818 최소, 최대
# https://www.acmicpc.net/problem/10818

a = int(input())
l = list(map(int, input().split()))
l.sort()
print(l[0],l[-1])