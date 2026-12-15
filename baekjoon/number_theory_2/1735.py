# 1735 분수 합
# https://www.acmicpc.net/problem/1735
num = []
for i in range(2):
    num.append(list(map(int,input().split())))

a = num[0][0]
b = num[0][1]

c = num[1][0]
d = num[1][1]

bot = b * d
top = b*c + a*d
x = bot
botlist = []
i = 2
while x> 1:
    if x % i == 0:
        botlist.append(i)
        x //= i
    else:
        i += 1
for p in botlist:
    if top % p == 0:
        top //= p
        bot //= p
print(top, bot)