def merge(a,b):
    n = max(len(a),len(b))
    c=[]
    for i in range(n):
        if(a[i]>b[i]):
            c.append(b[i])


def mergesort(L):
    n = len(L)
    for i in range(n):
