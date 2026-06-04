filename ="pythonstuff\iitmbs\mayoppeset2\mkwrd.txt"
with open(filename,'r') as f:
    flin = f.readline().strip().split()
    l = int(flin[0])
    sc = flin[1]
    ans=""
    n = int(f.readline())
    a=0

    for i in range(n):
        ch = f.readline().strip()
        if len(ch)>=l and ch[0]==sc:
            ans+=ch[-1]
            
print(ans)

