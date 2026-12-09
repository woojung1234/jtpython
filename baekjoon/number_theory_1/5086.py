# 5086 배수와 약수
# https://www.acmicpc.net/problem/5086

while True:
    a, b = map(int, input().split())
    if a == 0 and b == 0:
        break

    f = b % a
    m = a % b
    if f != 0 and m != 0:
        print("neither")
    elif f == 0 :
        print("factor")
    elif m ==0:
        print("multiple")


