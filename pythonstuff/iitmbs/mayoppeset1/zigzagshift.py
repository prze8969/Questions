filename="pythonstuff\iitmbs\mayoppeset1\zigzaz.txt"
with open(filename,'r') as f:
    z = int(f.readline())
    s=0
    dir=1
    for line in f:
        ch = line.rstrip("\n")
        print(" "*s + ch)
        
        if z>1:
            if s == z-1:
                dir = -1
            elif s==0:
                dir = 1
            s += dir
        