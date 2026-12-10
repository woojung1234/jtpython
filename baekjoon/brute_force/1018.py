# 1018 체스판 다시 칠하기
# https://www.acmicpc.net/problem/1018

n, m = map(int, input().split())
chess = []
chess_B = []
chess_W = []
for i in range(n):
    chess.append(list(input()))
line_B = []
line_W = []
for i in range(m):
    if i % 2 == 0:
        line_B.append('B')
    else:
        line_B.append('W')

for i in range(m):
    if i % 2 == 0:
        line_W.append('W')
    else:
        line_W.append('B')

for i in range(n):
    if i % 2 == 0:
        chess_B.append(line_B)
    else:
        chess_B.append(line_W)

for i in range(n):
    if i % 2 == 0:
        chess_W.append(line_W)
    else:
        chess_W.append(line_B)
answer = 64
for a in range(n - 7):
    for b in range(m - 7):
        cnt_B = 0
        cnt_W = 0
        for i in range(8):
            for j in range(8):
                if chess[a+i][b+j] != chess_B[i][j]:
                    cnt_B += 1
                if chess[a+i][b+j] != chess_W[i][j]:
                    cnt_W += 1
        answer = min(answer, cnt_B, cnt_W)

print(answer)