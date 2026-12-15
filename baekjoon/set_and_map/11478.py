# 11478 서로 다른 부분 문자열의 개수
# https://www.acmicpc.net/problem/11478

import sys
input = sys.stdin.readline

n = input().rstrip()
ln = len(n)
words = []
i = 0
a = 0
while True:
    words.append(n[a:i])
    i += 1
    if i == ln+1:
        i = 0
        a += 1
    if a == ln:
        break
words = set(words)
print(len(words) - 1)

#list를 만들어서 집어 박아야됨..