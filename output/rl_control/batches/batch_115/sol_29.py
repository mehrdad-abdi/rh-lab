import re

def text_lowercase_underscore(text):
    # The regular expression pattern checks for sequences of lowercase letters followed by an underscore
    pattern = re.compile(r'^[a-z]+_[a-z]+$')
    return bool(pattern.match(text))

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = {
        "aab_cbbbc": True,
        "aab_Abbbc": False,
        "Aaab_abbbc": False,
        "example": True,
        "example_": False,
        "_example": False,
        "example_example": True,
        "": False
    }

    all_passed = True
    for text, expected in test_cases.items():
        result = text_lowercase_underscore(text)
        if result != expected:
            print(f"Failed for {text}. Expected {expected}, got {result}.")
            all_passed = False

    if all_passed:
        print("All test cases passed!")

check_solution()
