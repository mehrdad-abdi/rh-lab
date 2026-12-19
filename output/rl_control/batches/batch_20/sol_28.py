import re

def extract_quotation(text):
    """
    Extracts values between quotation marks " " in the given string.
    
    Parameters:
    text (str): The input string containing quotation marks.
    
    Returns:
    list: A list of values found between quotation marks.
    """
    # Regular expression to match values between quotation marks
    pattern = r'"([^"]*)"'
    # Find all matches
    matches = re.findall(pattern, text)
    return matches

# Check function to verify the correctness of the solution
def check_solution():
    assert extract_quotation('Cortex "A53" Based "multi" tasking "Processor"') == ['A53', 'multi', 'Processor']
    assert extract_quotation('Cast your "favorite" entertainment "apps"') == ['favorite', 'apps']
    assert extract_quotation('Watch content "4k Ultra HD" resolution with "HDR 10" Support') == ['4k Ultra HD', 'HDR 10']
    assert extract_quotation("Watch content '4k Ultra HD' resolution with 'HDR 10' Support") == []
    print("All tests passed!")

# Run the check function
check_solution()
