n = int(input())
cnt_1 = 0
cnt_2 = 0
lists = []
lists_2 = []
for i in range(1,n+1):
    if i % 2 == 0:
        cnt_1 +=1
        lists.append("* "*cnt_1)
        if i<n:
            lists.append('\n')
    if i % 2 != 0:
        lists.append("* "*(n-cnt_2))
        if i <n:
            lists.append('\n')
        cnt_2 +=1

        

print(''.join(lists),end='')
print()
print(''.join(lists[::-1]))