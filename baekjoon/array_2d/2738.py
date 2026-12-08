# 2738 행렬 덧셈
# https://www.acmicpc.net/problem/2738
mat_a =[]
mat_b = []
n,m = map(int, input().split())
for i in range(n):
    row = list(map(int, input().split()))
    mat_a.append(row)

for i in range(n):
    row = list(map(int, input().split()))
    mat_b.append(row)


for i in range(n):
    
    row = []
    for j in range(m):
        row.append(mat_a[i][j] + mat_b[i][j])
    
    print(*row)