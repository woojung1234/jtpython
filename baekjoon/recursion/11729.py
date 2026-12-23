# 11729 하노이 탑 이동 순서
# https://www.acmicpc.net/problem/11729
move = []
def hanoi(n, start, end, via):
    if n == 1:
        move.append(f"{start} {end}")
        return
    hanoi(n-1, start, via, end)
    move.append(f"{start} {end}")
    hanoi(n-1, via, end, start)

n = int(input())
hanoi(n, 1, 3, 2)
print(len(move))
print("\n".join(move))