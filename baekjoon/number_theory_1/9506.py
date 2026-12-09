# 9506 약수들의 합
# https://www.acmicpc.net/problem/9506

while True:
    a = int(input())
    if a == -1:
        break
    factor = []
    j = 1
    f_sum = 0
    for i in range(a):
        
        if a % j == 0 and a != j:
            factor.append(j)
            f_sum += j
        j+=1
    if f_sum == a:
        print(f"{a} = " + " + ".join(map(str, factor)))
    else:
        print(f"{a} is NOT perfect.")