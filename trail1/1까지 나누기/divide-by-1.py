n = int(input())
cnt = 0
i = 1
for i in range(1,n+1):
    if n<=1:
        break
    n = n//i
    cnt +=1     
    
print(cnt)