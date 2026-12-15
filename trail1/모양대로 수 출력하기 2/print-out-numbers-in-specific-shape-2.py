n = int(input())
cnt = 1
res = 0
for i in range(n):
    for j in range(1, n+1):
        res = cnt * 2
        if res>=8:
            cnt = 0
        print(res,end = ' ')
        cnt +=1
    print()