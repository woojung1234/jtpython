# 5073 삼각형과 세 변
# https://www.acmicpc.net/problem/5073

while True:
    a, b, c = map(int, input().split())
    length = [a, b, c]
    max_leng = max(length)
    length.remove(max_leng)
    sum_leng = sum(length)
    if a == 0 and b == 0 and c == 0:
        break
    if max_leng < sum_leng:

        if a == b and b == c:
            print("Equilateral")
        elif a == b or b == c or a == c:
            print("Isosceles")
        elif a != b and b != c and c != a:
            print("Scalene")
    else:
        print("Invalid")