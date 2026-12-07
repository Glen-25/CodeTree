flag = True
lists = []
for i in range(5):
    n = int(input())
    lists.append(n)
for k in lists:
    if k % 3 != 0:
        flag = False

if flag:
    print(1)
else:
    print(0)