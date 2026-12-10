n = int(input())
for i in range(n):
    k = n-i
    for j in range(2*k-1):
        print('*',end=' ')
    print()
    if i!=n-1:
        for j in range(i+1):
            print('  ',end ='')
for i in range(1,n):
    k= n-i
    for j in range(k-1):
        print('  ',end='')
    for j in range(2*i+1):
        print('*',end=' ')
    print()
    