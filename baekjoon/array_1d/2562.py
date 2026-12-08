# 2562 최댓값
# https://www.acmicpc.net/problem/2562
l = []
for _ in range(9):
    l.append(int(input()))
m = max(l)    
print(m)
print(l.index(m)+1)