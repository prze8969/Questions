def selectsort(L):
    n  = len(L)
    if n<1:
        return L
    for i in range(n):
        mpos = i
        for j in range(i+1,n):
            if L[j]<L[mpos]:
                mpos = j
        (L[i] , L[mpos])=(L[mpos],L[i])
    return L

L = [9,7,8,1,2,5,4,3,6]
print(selectsort(L))

'''
Explaination :
i = 0
mpos = i = 0
j range = i+1 to n = 1 to n

pivot point 9
iterates thru the array's index 1 to n
compare 9 with everyone

find the smallest
j = 1
L[1]<L[mpos] => 7 < 9 => True
mpos = 1 => L[mpos] = 7
j = 2 
L[2] < L[mpos] => 8 < 7 => False
j = 3
L[3] < L[mpos] => 1 < 7 => True
mpos = 1 = > L[mpos] = 1
j = 4
..
further all will be false since 1 is the smallest

Now we swap the ith element with the mpos one

minimum element will go to the start, i.e 0th index 
and 0th index guy will go to mpos's place


Now when i = 1
j's range = 2 to n
so j can never access 0th index 
and now itd find the minimum from 2 to n 
and swap it to 1st index


and it goes on until i reaches n 


'''