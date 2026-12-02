sum_val= 0
n = int(input())
for _ in range(n):
    k = int(input())
    if k % 2 !=0 and k % 3 ==0:
        sum_val+=k

print(sum_val)