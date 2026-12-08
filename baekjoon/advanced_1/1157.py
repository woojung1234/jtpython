# 1157 단어 공부
# https://www.acmicpc.net/problem/1157

s = input().upper()
result = []
alpha = 'abcdefghijkmlnopqrstuvwxyz'
alpha = alpha.upper()
cnt = []
for i in range(len(alpha)):
    cnt.append(0)

for i in range(len(s)):
    for j in range(len(cnt)):
        if s[i] == alpha[j]:
            cnt[j] += 1
check = 0
for i in range(len(cnt)):
    if max(cnt) == cnt[i]:
        check += 1

if check > 1:
    print ("?")
else:
    print(alpha[cnt.index(max(cnt))])
            
