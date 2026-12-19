def text_lowercase_underscore(text):
    """
    Check if the given string contains sequences of lowercase letters joined with an underscore.
    
    :param text: str - The string to check.
    :return: bool - True if the string contains lowercase letters joined with an underscore, False otherwise.
    """
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function with provided data points
assert text_lowercase_underscore("aab_cbbbc") == (True)
assert text_lowercase_underscore("aab_Abbbc") == (False)
assert text_lowercase_underscore("Aaab_abbbc") == (False)
