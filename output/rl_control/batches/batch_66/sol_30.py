def find_substring(words, target):
    """
    Check if the target substring is present as a substring in any of the given list of strings.

    Parameters:
    words (list): List of strings to search within.
    target (str): The substring to search for.

    Returns:
    bool: True if the target substring is found in any of the strings, False otherwise.
    """
    return any(target in word for word in words)
