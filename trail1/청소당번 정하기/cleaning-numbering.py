n = int(input())
cnt_class = 0
cnt_floor = 0
cnt_toilet = 0
for i in range(1,n+1):
    if i % 2 ==0:
        cnt_class +=1
    if i % 3 ==0:
        cnt_floor +=1
    if i % 12 == 0:
        cnt_toilet +=1
        cnt_floor -=1
    if i % 6 == 0:
        cnt_class -=1

    
print(cnt_class,cnt_floor,cnt_toilet)