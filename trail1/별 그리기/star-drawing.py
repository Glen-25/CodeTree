n = int(input())

for i in range(n):
    x = n-i
    for j in range(x-1):
        print(' ',end='')
    for j in range(2*i+1):
        print('*',end='')
    print()
for i in range(n-1):
    x= n-i
    for j in range(i+1):
        print(' ',end='')
    for j in range(2*x-3):
        print('*',end='')
    print()