cnt = 0
sum_val = 0
aver_val = 0
for _ in range(10):
    n = int(input())
    if n>=0 and n<=200:
        cnt +=1
        sum_val += n
aver_val = sum_val / cnt
print(sum_val, round(aver_val,1))
