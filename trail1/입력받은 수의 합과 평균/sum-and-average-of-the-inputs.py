n = int(input())
sum_val = 0
aver_val = 0
cnt = 0
for _ in range(n):
    n = int(input())
    sum_val += n
    cnt +=1

aver_val = round(sum_val/cnt,1)
print(sum_val, aver_val)