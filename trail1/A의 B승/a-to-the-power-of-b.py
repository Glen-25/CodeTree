prob = 1
a,b = map(int,input().split())
for _ in range(b): # 5번 수행
    prob *= a
    
print(prob)