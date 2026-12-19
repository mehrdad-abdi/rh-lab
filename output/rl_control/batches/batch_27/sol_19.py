import re

def extract_values(text):
    """
    Extracts values between quotation marks from a string.

    Parameters:
    text (str): The input string from which values between quotation marks are to be extracted.

    Returns:
    list: A list of values extracted between quotation marks.
    """
    # Using regular expression to find all values enclosed in double quotes
    matches = re.findall(r'"([^"]*)"', text)
    return matches

# Example usage
assert extract_values('"Python", "PHP", "Java"') == ['Python', 'PHP', 'Java']
assert extract_values('"python","program","language"') == ['python','program','language']
assert extract_values('"red","blue","green","yellow"') == ['red','blue','green','yellow']
