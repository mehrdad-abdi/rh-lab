import re

def extract_quotation(text):
    """
    Extracts all values enclosed in double quotes from the given string.
    
    Args:
    text (str): The string from which to extract the values.
    
    Returns:
    list: A list of strings containing all extracted values enclosed in double quotes.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, text)
    return matches

# Check function to verify the correctness of the solution
def check_solution():
    assert extract_quotation('Cortex "A53" Based "multi" tasking "Processor"') == ['A53', 'multi', 'Processor']
    assert extract_quotation('Cast your "favorite" entertainment "apps"') == ['favorite', 'apps']
    assert extract_quotation('Watch content "4k Ultra HD" resolution with "HDR 10" Support') == ['4k Ultra HD', 'HDR 10']
    assert extract_quotation("Watch content '4k Ultra HD' resolution with 'HDR 10' Support") == []
    print("All tests passed!")

# Run the check function to verify the solution
check_solution()
