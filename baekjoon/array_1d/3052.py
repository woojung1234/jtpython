# 3052 나머지
# https://www.acmicpc.net/problem/3052

l = []
i = 0
k = 0
j = 0
remain = 10
for i in range(10):
    l.append(int(input())%42)
for k in range(10):
    for j in range(k):
        if l[k] == l[j]:
            remain -= 1
            break
print(remain)