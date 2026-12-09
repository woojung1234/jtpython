# 2501 약수 구하기
# https://www.acmicpc.net/problem/2501
factor = [0]
a, b = map(int, input().split())
j = 1
for i in range(a):
    if a % j== 0:
        factor.append(i+1)
    j += 1
if len(factor)-1 >= b:
    print(factor[b])
else:
    print(0)
