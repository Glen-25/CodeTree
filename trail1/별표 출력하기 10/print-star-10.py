import io
from contextlib import redirect_stdout
def solve():
    n = int(input())
    cnt = 0
    cnt_2 = 0

    for i in range(1,n+1):
        if i % 2 !=0:
            cnt+=1
            print("* "*cnt)
        if i % 2 == 0:
            print('* '*(n-cnt_2))
            cnt_2+=1
buf = io.StringIO()
with redirect_stdout(buf):
    solve()
printed = buf.getvalue()
print(printed,end='')
print('\n'.join(printed.splitlines()[::-1])) 
        
    


