import re

def extract_values(input_string):
    """
    Extracts values between quotation marks from a string.
    
    Args:
    input_string (str): The string from which to extract values.
    
    Returns:
    list: A list of extracted values.
    """
    # Use regular expression to find all occurrences of values between double quotes
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, input_string)
    return matches

# Check function to verify the correctness of the solution
def check_function():
    assert extract_values('"Python", "PHP", "Java"')==['Python', 'PHP', 'Java']
    assert extract_values('"python","program","language"')==['python','program','language']
    assert extract_values('"red","blue","green","yellow"')==['red','blue','green','yellow']
    print("All test cases passed!")

# Run the check function
check_function()
