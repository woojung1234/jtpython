# 10809 알파벳 찾기
# https://www.acmicpc.net/problem/10809

s = input()
k = 0
result = []
alphabet = 'abcdefghijklmnopqrstuvwxyz'
for k in range(len(alphabet)):
    pos = -1
    for j in range(len(s)):
        if s[j] == alphabet[k]:
            pos = j
            break
    result.append(pos)

print(*result)