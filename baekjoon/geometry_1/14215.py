# 14215 세 막대
# https://www.acmicpc.net/problem/14215

a, b, c = map(int, input().split())
s = [a,b,c]
max_s = max(s)
s.remove(max_s)
sum_s = sum(s)
max_ss = max(s)

ss = [a,b,c]
if max_s < sum_s:
    print(sum(ss))
else:
    print(sum_s+sum_s -1)