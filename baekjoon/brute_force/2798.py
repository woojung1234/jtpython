# 2798 블랙잭
# https://www.acmicpc.net/problem/2798
n ,m = map(int, input().split())
card = list(map(int, input().split()))
sum_card = []
for i in range(n):
    for j in range(i+1, n):
        for k in range(j+1, n):
            a = card[i] + card[j] + card[k]
            if a <= m :
                sum_card.append(a)
print(max(sum_card))
