# 1316 그룹 단어 체커
# https://www.acmicpc.net/problem/1316

a = int(input())
s = []
for _ in range(a):
    s.append(input())

result = 0
for i in range(a):
    cnt = []
    is_group = True
    for j in range(len(s[i])):
        c = s[i][j]
        if c in cnt and cnt[-1] != c:
            is_group = False
            break
        cnt.append(s[i][j])
    if is_group:
        result += 1
print(result)


