import re

def extract_quotation(s):
    """
    Extracts all values enclosed in quotation marks from the given string.
    
    Args:
    s (str): The string from which to extract values.
    
    Returns:
    list: A list of strings, each containing a value enclosed in quotation marks.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches

# Check function to verify the correctness of the solution
def check_extract_quotation():
    assert extract_quotation('Cortex "A53" Based "multi" tasking "Processor"') == ['A53', 'multi', 'Processor']
    assert extract_quotation('Cast your "favorite" entertainment "apps"') == ['favorite', 'apps']
    assert extract_quotation('Watch content "4k Ultra HD" resolution with "HDR 10" Support') == ['4k Ultra HD', 'HDR 10']
    assert extract_quotation("Watch content '4k Ultra HD' resolution with 'HDR 10' Support") == []
    print("All checks pass.")

# Run the check function
check_extract_quotation()
