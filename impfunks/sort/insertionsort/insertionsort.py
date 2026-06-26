def insertionsort(L):
    n = len(L)
    if n<1:
        return (L)
    for i in range(n):
        j=i
        while(j>0 and L[j]<L[j-1]):
            (L[j ],L[j-1])=(L[j-1],L[j])
            j-=1
    return(L)


L = [9,7,8,1,2,5,4,3,6]
print(insertionsort(L))
'''

i ranges from 0 to n
j = i 
j = 0 nothing is done
so it initated at 1st pos
checks the condition j>0
checks the condtion L[j] < L[j-1]

L[1] < L[0] ??
7<9 ?? Yes
so it runs inside the while loop

and it swaps the bigger element to the smaller

and does j--
and now since j = 0 it runs the i = 2 loop

and now it starts at j = 2 an

then it checks if 
the 3rd and 2nd position  is sorted or nah
        if it is sorted then it exits the while loop
        and doesnt doesnt care about the j 
        and then goes to the i = 3 loop

        if it isnt sorted then it sorts it
        and then does j-- and then checks if 2nd and 1st is
        sorted and then swaps the elements


now then it checks 4th and 3rd element
then checks if its sorted
if yes, goes ahead
if no, swaps and checks
    if 3rd and 2nd is sorted
    and then if 2nd and 1st is sorted

and this continues at the end
'''