n = int(input())
x = 11
y=11
for i in range(n):
    for j in range(n):
        print(y,end=' ')
        if j != (n-1):
            y = y+2
    print()
    x +=2
    y=x