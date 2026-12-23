# 24060 알고리즘 수업 - 병합 정렬 1
# https://www.acmicpc.net/problem/24060
cnt = 0
result = -1
def merge(a, p, q, r):
    i = p
    j = q + 1
    global cnt, result
    tmp = []
    while i <= q and j <= r:
        if a[i] <= a[j]:
            tmp.append(a[i])
            i += 1
        else:
            tmp.append(a[j])
            j += 1
    while i <= q:
        tmp.append(a[i])
        i += 1
    while j <= r:
        tmp.append(a[j])
        j += 1
    i = p
    t = 0
    while i <= r:
        a[i] = tmp[t]
        cnt += 1
        if cnt == k:
            result = a[i]
        i += 1
        t += 1
def merge_sort(a, p, r):
    if p < r :
        q = (p + r) // 2
        merge_sort(a, p, q)
        merge_sort(a, q+1, r)
        merge(a, p, q, r)

import sys
input = sys.stdin.readline

n, k = map(int, input().split())
l = list(map(int, input().split()))

merge_sort(l, 0, n-1)
print(result)