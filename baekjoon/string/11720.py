# 11720 숫자의 합
# https://www.acmicpc.net/problem/11720
n = int(input())
s = str(input())
i = 0
l = []
answer = 0
for i in range(n):
    l.append(int(s[i]))
    answer += l[i]
print(answer)