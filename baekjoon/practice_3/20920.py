# 20920 영단어 암기는 괴로워
# https://www.acmicpc.net/problem/20920

import sys
input = sys.stdin.readline
n, m = map(int, input().split())
cnt = {}
for i in range(n):
    a = input().rstrip()
    if len(a) >= m:
        cnt[a] = cnt.get(a, 0) + 1
words = sorted(cnt, key = lambda w: (-cnt[w], -len(w), w))
print("\n".join(words))