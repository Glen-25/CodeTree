n= int(input())
for i in range(n,0,-1):
    for p in range(i):
        for k in range(i,0,-1):
            print('*',end='')
        print(end=' ')

    print()