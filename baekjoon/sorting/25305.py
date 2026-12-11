# 25305 커트라인
# https://www.acmicpc.net/problem/25305

n, k = map(int, input().split())
score = list(map(int, input().split()))
score.sort()
print(score[-k])