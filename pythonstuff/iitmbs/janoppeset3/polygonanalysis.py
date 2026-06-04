import math

def det(p1,p2):
    a, b = p1[0],p1[1]
    c,d = p2[0],p2[1]
    return a*d-b*c
def det_2x2(m)->float:
    """Determinant of a 2x2 matrix."""
    a,b,c,d = *m[0], *m[1]
    return a*d - b*c

def distance(p1:tuple,p2:tuple)->float:
    """Euclidean distance between two points."""
    x1, y1, x2, y2 = *p1, *p2
    return math.sqrt((x1-x2)**2 + (y1-y2)**2)

def zcross(A,B,C):
    """Z component of the cross product of the vectors formed by AB and BC.
    
    Args:
        A,B,C (tuple): Points A,B,C as (x,y) tuples.

    Returns:
        float: z component of the corss product.
    """
    ax, ay, bx, by, cx, cy = *A, *B, *C
    # computing vectors AB and BC by B-A and C-B
    ab,bc = (bx-ax, by-ay) , (cx-bx, cy-by)
    return det_2x2([ab,bc])

def perimeter(points: list) -> float:
    """Calculate the perimeter of the polygon.
    
    Args:
        points (list[tuple]): 
            List of tuple of representing the polygon 
            in the anti-clockwise order.

    Returns:
        float: the perimeter of the polygon.
    """
    peri=0
    for i in range(len(points)-1):
       peri+= distance(points[i+1],points[i])
    peri+=distance(points[0],points[-1])
    return peri

        

    

def bounding_box(points: list) -> tuple:
    """Calculate the bounding box of the polygon.
    
    Args:
        points (list[tuple]): 
            List of tuple of representing the polygon 
            in the anti-clockwise order.

    Returns:
        bottom_left (tuple), top_right (tuple): 
            coordinates of the bottom left and top right 
            vertices of the bounding box.
    """
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    return ((min(xs),min(ys)),(max(xs),max(ys)))
    

def area(points: list):
    """Calculate the area of the polygon using the shoelace formula.
    
    Args:
        points (list[tuple]): 
            List of tuple of representing the polygon 
            in the anti-clockwise order.

    Returns:
        (int|float): the area of the polygon.
    """
    a=0
    for i in range(len(points)-2):
        a+=det(points[i],points[i+1])
    a+=det(points[0],points[-1])
    a = a*(1/2)
    
    return sum(det_2x2([p1,p2]) for p1,p2 in zip(points , points[1:]+points[:1]))/2

def is_convex(points: list) -> bool:
    """Check if the polygon is convex using cross products.
    
    Args:
        points (list[tuple]): 
            List of tuple of representing the polygon 
            in the anti-clockwise order.

    Returns:
        (bool): True if the polygon is convex else concave.
    """
    z=0
    n = len(points)
    points+=points[:2]
    for i in range(n):
        if(zcross(points[i],points[i+1],points[i+2]) >0):
            continue
        else:
            return False
    return True  
points = [(2, 1), (5, 2), (2, 3), (4, 5), (0, 4)]
ans = is_convex(points)
print(ans)
