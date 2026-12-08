# 2563 색종이
# https://www.acmicpc.net/problem/2563



paper = []

for i in range(100):
    paper.append([0]*100)
a = int(input())
for _ in range(a):
    n, m = map(int, input().split())
    for i in range(n, n+10):
        for j in range(m, m+10):
            paper[i][j] = 1

total = 0
for row in paper:
    total += row.count(1)
print(total)
    