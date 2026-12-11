# 1181 단어 정렬
# https://www.acmicpc.net/problem/1181

import sys
input = sys.stdin.readline

n = int(input())
word = []
for _ in range(n):
    word.append(input().rstrip())
word2 = list(set(word))
word2.sort(key = lambda p: (len(p), p) )
for i in word2:
    print(i)