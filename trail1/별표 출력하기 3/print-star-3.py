n = int(input())
for i in range(n+1):
    x = n-i
    for j in range(2*x-1):
        print('*',end=' ')
    print()
    for j in range(i+1):
        print('  ',end='')
