def reversed_squares(l):
    """
    Takes a list of numbers and returns a new list containing the
    squares of the elements in reverse order.

    Args:
        l (list): A list of numbers.

    Returns:
        list: A new list with squares in reverse order.

    Examples:
        >>> reversed_squares([1, 2, 3])
        [9, 4, 1]
        >>> reversed_squares([])
        []
        >>> reversed_squares([-2, 5])
        [25, 4]
    """
    ansl=[]
    for i in reversed(range(len(l))):
        a = abs(l[i])
        ansl.append(a**2)
    print(ansl)

l = [1, 2, 3, 4, 5]
reversed_squares(l)