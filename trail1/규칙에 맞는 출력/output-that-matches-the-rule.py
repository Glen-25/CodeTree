n = int(input())
cnt = 0
for i in range(1,n+1):
    for j in range(i,0,-1):
        k = n - j + 1
        print(k,end=' ')
    print()