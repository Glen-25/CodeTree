n = int(input())
valid = False
for i in range(2,n):
    if n % i ==0:
        valid = True
if valid:
    print('C')
else:
    print('N')
