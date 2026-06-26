from itertools import permutations

def get_gap_sets(n):
    result = []
    lim = 4 *n
    for a in range(1, lim):
        for b in range(a+1, lim):
            for c in range(b+1, lim):
                result.append((a, b, c))
    return result

t = int(input())
for i in range(t):
    n = int(input())
    lst = [0] * 4 * n
    elem = list(range(1,n+1))
    for x in range(1,n+1):
        s = lst.index(0)
        p = False
        gap_sets = get_gap_sets(n)
        for (d1,d2,d3) in gap_sets:
            p1,p2,p3,p4 = s , s+d1,s+d1+d2, s+d1+d2+d3
            if p4<4*n and lst[p1]==0 and lst[p2]==0 and lst[p3]==0 and lst[p4]==0:
                
                lst[p1] = lst[p2] = lst[p3] = lst[p4] = x
                p = True
                break
        if p == True:
            break

    print(*lst)




