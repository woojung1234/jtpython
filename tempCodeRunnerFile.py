a, b = map(int, input().split())
c = int(input())

if c >= 60:
    a += 1
    b += (c - 60)
    if b > 59:
        a += 1
        b -= 60
        if a > 23:
            a = 0
else:
    b += c
    if b > 59:
        a += 1
        b -= 60
        if a > 23:
            a = 0

print(a, b)