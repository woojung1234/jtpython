# 2485 가로수
# https://www.acmicpc.net/problem/2485

# 2, 3
# 1 3 6 8 -> 2와 3의 최대 공약수 = 1
def gcd(x, y):
    while y > 0:
        x, y = y, x%y
    return x

n = int(input())
tree = []
for _ in range(n):
    tree.append(int(input()))
dist = []
for i in range(n-1):
    dist.append(tree[i+1] - tree[i])
dist = sorted(dist)
x = dist[0]
y = dist[1]

g = dist[0]
for d in dist[1:]:
     g = gcd(g, d)

print((tree[-1] - tree[0]) // g + 1 - n) 