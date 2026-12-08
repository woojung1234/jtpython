# 2941 크로아티아 알파벳
# https://www.acmicpc.net/problem/2941

chroa = ['c=', 'c-', 'dz=', 'd-', 'lj', 'nj', 's=', 'z=']
s = input()
for i in chroa:
    s = s.replace(i, "*")
print(len(s))
    