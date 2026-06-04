def starts_with_greeting(s):
    """
    Checks whether a given string starts with 'Hello ' or 'Hi '.

    Args:
        s (str): The string to check.

    Returns:
        bool: True if the string starts with 'Hello ' or 'Hi ', False otherwise.

    Examples:
        >>> starts_with_greeting('Hello there')
        True
        >>> starts_with_greeting('Hi friend')
        True
        >>> starts_with_greeting('Good morning')
        False
        >>> starts_with_greeting('HiThere')
        False
    """
    g =["hello" , "hi"]
    s = s.split(" ")
    if s[0].lower() in g:
        print(True)
    else: 
        print(False)

starts_with_greeting("Hello World")
starts_with_greeting("Hi There")
starts_with_greeting("Greetings Earthling")
starts_with_greeting("HelloWorld")