# 1037 약수
# https://www.acmicpc.net/problem/1037

n = int(input())
l = list(map(int, input().split()))
l = sorted(l)

print(l[0] * l[-1])