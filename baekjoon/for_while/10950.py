a = int(input())
i = 0
k = 0
b = []
c = []
while i < a:
    x, y = map(int, input().split())
    b.append(x)
    c.append(y)
    i += 1
while k < a:
    print(b[k] + c[k])
    k += 1