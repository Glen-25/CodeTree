n = int(input())
cnt = 1

for i in range(n):
    for j in range(n,0,-1):
        print(cnt*j,end=' ')
    cnt+=1   
    print()


