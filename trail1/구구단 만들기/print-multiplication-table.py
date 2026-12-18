a,b = map(int,input().split())

for i in range(1,10):
    for j in range(b,a-1,-1):
        if j % 2 == 0 and j > a:
           print(f'{j} * {i} = {i*j} / ',end='')
        elif j % 2 == 0:
            print(f'{j} * {i} = {i*j}',end='')
    
    print()
