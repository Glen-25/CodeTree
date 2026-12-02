sum_val = 0
aver_val = 0
cnt = 0
a,b = map(int,input().split())
for i in range(a,b+1):
    if i % 5 ==0 or i % 7 ==0:
        cnt +=1
        sum_val +=i
        aver_val = round(sum_val/cnt,1)

print(sum_val, aver_val)