def is_reverse_combined_palindrome(s1: str, s2: str) -> str:
    '''
    Given two strings, 
    - Reverses the first string
    - Concatenates it with the second string
    - Checks if the result is a palindrome or not

    Examples:
    >>> is_reverse_combined_palindrome("mad", "am")
    False
    >>> is_reverse_combined_palindrome("dam", "am")
    True

    Args:
        s1 (string): The first string
        s2 (string): The second string

    Returns:
        str : check the palindrome or not
    '''
    s1rev = s1[::-1]
    sn = s1rev + s2
    def ispalli(s):
        srev = s[::-1]
        if srev == s:
            return True
        return False
    print(ispalli(sn))

is_reverse_combined_palindrome("mad","am")
    