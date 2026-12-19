def extract_values(s):
    """
    Extracts values between quotation marks from a given string.
    
    Args:
    s (str): The input string containing values enclosed in quotation marks.
    
    Returns:
    list: A list of values extracted from the input string.
    """
    values = []
    i = 0
    while i < len(s):
        if s[i] == '"':
            start = i
            i += 1
            while i < len(s) and s[i] != '"':
                i += 1
            values.append(s[start+1:i])
            i += 1
        i += 1
    return values
