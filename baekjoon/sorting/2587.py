# 2587 대표값2
# https://www.acmicpc.net/problem/2587
mid = []
total = 0
for i in range(5):
    num = int(input())
    mid.append(num)
    total += num
mid.sort()
print(int(total/5))
print(mid[2])