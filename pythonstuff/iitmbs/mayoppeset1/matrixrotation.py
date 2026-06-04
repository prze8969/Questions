filename = "pythonstuff\iitmbs\mayoppeset1\matrixrotate.txt"
# with open(filename,'r') as f:
#     for line in f:
#         n,m = map(int,line.split())
#         print(m,n)
#         # for i in range(m-1):
#         #     for j in range(n-1):
#         #         print(a[i],a[j])

with open(filename,'r') as f:
    m,n = map(int,f.readline().strip().split())

    matrix = [
    list(map(int,f.readline().strip().split()))
    for i in range(m)
    ]
    #ezway
    revmat = [col[::-1] for col in zip(*matrix)]

    for c in revmat:
        print(*c)

    #norm way
    rotated=[]
    for col in range(n):
        new_row=[]
        for row in reversed(range(m)):
            new_row.append(matrix[row][col])
        rotated.append(new_row)

    for i in range(len(rotated)):
        for j in range(len(rotated)):
            print(rotated[i][j],end=" ")
        print()