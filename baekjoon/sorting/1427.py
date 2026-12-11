# 1427 소트인사이드
# https://www.acmicpc.net/problem/1427

n = input()
sort_n = []
for i in range(len(n)):
    sort_n.append(n[i])

sn = sorted(sort_n, reverse=True)
result = ""
for i in sn:
    result += i
print(result)