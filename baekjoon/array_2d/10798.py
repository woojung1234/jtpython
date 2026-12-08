# 10798 세로읽기
# https://www.acmicpc.net/problem/10798

mat = []
for i in range(5):
    a = input()
    mat.append(a)

result = ""
for j in range(15):
    for i in range(5):
        if j < len(mat[i]):
            result += mat[i][j]
print(result)