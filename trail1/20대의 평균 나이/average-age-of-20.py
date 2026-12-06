cnt = 0
sum_val = 0
while True:
    n = int(input())
    if n < 20 or n>=30:
        break
    sum_val += n
    cnt +=1
aver_val = round(sum_val/cnt,2)
print(f'{aver_val:.2f}')