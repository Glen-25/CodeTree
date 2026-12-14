n = int(input())
print('* '*n,end='')
for i in range(1,n+1):
    for j in range(1,n+1):
        if i>1:
            if j % 2 == 0 and i <=j:
                print('* ', end="")
            else:
                print('  ', end="")    
    print()