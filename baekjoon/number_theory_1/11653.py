# 11653 소인수분해
# https://www.acmicpc.net/problem/11653

a = int(input())
i = 2
while a>1:
    if a % i == 0:
        print(i)
        a /= i
        
    else:
        i+=1
    