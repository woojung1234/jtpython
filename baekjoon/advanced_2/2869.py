# 2869 달팽이는 올라가고 싶다
# https://www.acmicpc.net/problem/2869

a, b, v = map(int, input().split())
days = (v-a + (a-b) - 1) // (a-b) + 1
print(days)
