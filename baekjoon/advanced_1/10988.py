# 10988 팰린드롬인지 확인하기
# https://www.acmicpc.net/problem/10988

s = input()
answer = 1
for i in range(len(s)//2):
    if s[i] != s[len(s)-1-i]:
        answer=0
        break
print(answer)