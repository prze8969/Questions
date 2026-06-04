#brute force approach
def brute_gcd(m,n):
    cf = 1
    for i in range(1,min(m,n)+1):
        if(m%i)==0 and (n%i)==0:
            cf = i
    return cf

#Time complexity = O(min(n,m))
#Space complexity = O(1)
'''
For the time complexity, the loop runs only min(m,n) times, as given in the
for loop

space its just 1 because one var 'cf' is used
'''
###############################################################################
'''
recursive gcd
if gcd(m,n) = d
we can say m = ad and n = bd
now m - n = (a-b)d
so gcd(m,m-n) = d too
but here m - n is smaller then m and probably smaller or bigger then n 
like 8,12 -> 12,4 -> here m-n is smaller
like 12,2 -> 12,10 -> here m-n is larger then n

hence to avoid confusion we can just take it as gcd(n,m-n) saying m-n is smaller
then both  
now before it was gcd(m,n) and now its of n , m-n , where both are 
significantly smaller, which reduces the complexity

'''

def recurse_gcd(m,n):
    (a,b) = (abs(max(m,n)),abs(min(m,n)))
    if a%b==0:
        return b
    else:
        return recurse_gcd(b,a-b)


#Time complexity = O(max(n,m))
#Space complexity = O(max(n,m))
'''
For time complexity, the loop runs until the absolute limit
if it has gcd(10000,1) it will run 10000 times, till it reaches its result

in the brute force approach, we could see how its till only min , bcuz of loops
differently

hence its worse then brute force

plus the space complexity is ther because of recursion
'''
###############################################################################
'''
Euclidean algorithm:

here instead of doing recurvise subtration, here we use mod
since it goes like a -> a-b -> a-2b -> a-3b ...-> a-kb and so on

now the max value k can take so as to make sure a-kb >= 0
is a >= kb
k<= a/b
or k = floor(a/b)

or k = a//b

now a - kb = r (remaining smt which is less then b)

but we can do it in more efficent and better way

a mod b = r
since r literally represents the remainder from the normal division 
which the k represents the quoitent and a,b are divident and divsor

we can compute gcd by :
r = m%n 
m = n
n = r
ex : 8 , 12
gcd(8 , 12) = gcd(n,m)
r = m % n = 12%8 = 4
m = 8 
n = 4
now gcd(8,4) = gcd(m,n)
r = m%n = 8%4 = 0
m = 4
n = 0

now gcd(4,0) = gcd(m,n)

since n = 0 hence its stopped

it will return m i.e 4


'''

#iterative
def euclid_gcd(m,n):
    (a,b) = (abs(max(m,n)),abs(min(m,n)))
    while(b!=0):
        r = a%b
        a = b
        b = r
    return a

#Time complexity = O(log(min(n,m)))
#Space complexity = O(1)


#recursive

def euclid_gcd_r(m,n):
    (a,b) = (abs(max(m,n)),abs(min(m,n)))
    if b ==0:
        return a
    else:
        r = a%b
        return euclid_gcd_r(b, r)
    
#Time complexity = O(log(min(n,m)))
#Space complexity = O(log(min(n,m)))

'''
A neat mathematical property of the Euclidean algorithm 
(proven by Lamé's Theorem) is that the remainder drops by at least 
half every two steps. Because the numbers shrink exponentially, the
number of steps scales logarithmically based on the smaller input.


Reason for the space complexity in recusive method is because of the presence 
the calls of the fucntion so many times

'''