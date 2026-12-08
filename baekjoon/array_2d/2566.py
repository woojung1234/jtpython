# 2566 최댓값
# https://www.acmicpc.net/problem/2566

mat_max = []
mat = []
index = []
for i in range(9):
    row = list(map(int, input().split()))
    mat.append(row)
    mat_max.append(max(row))
a = max(mat_max)

for i in range(9):
    for j in range(9):
        if mat[i][j] == a:
            print(a)
            print(i+1, j+1)
