def text_lowercase_underscore(text):
    """
    Checks if the given text contains sequences of lowercase letters joined with an underscore.

    Args:
    text (str): The text to check.

    Returns:
    bool: True if the text contains sequences of lowercase letters joined with an underscore, False otherwise.
    """
    # Regular expression to match sequences of lowercase letters joined with an underscore
    pattern = r'^[a-z]+_[a-z]+$'
    return bool(re.match(pattern, text))

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        ("aab_cbbbc", True),
        ("aab_Abbbc", False),
        ("Aaab_abbbc", False),
        ("hello_world", True),
        ("HELLO_WORLD", False),
        ("123", False),
        ("", False)
    ]

    for text, expected in test_cases:
        result = text_lowercase_underscore(text)
        assert result == expected, f"Failed for {text}: expected {expected}, got {result}"
    print("All test cases passed!")

# Run the check function to verify the solution
check_solution()
