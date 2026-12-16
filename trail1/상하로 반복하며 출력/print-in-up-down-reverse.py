n = int(input())
cnt = 0
for i in range(n):
    for j in range(1,n+1):
        if j % 2 !=0:
            print(i+1,end='')
        if j % 2 == 0:
            print(n-i,end='')
    print()