divisors = 0
n = int(input())
# 약수 구하기
for i in range(1,n):
    if n % i == 0:
        divisors += i
    if n == divisors:
        res = 'P'
    else:
        res = 'N'

print(res)