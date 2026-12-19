import re

def extract_quotation(s):
    """
    Extracts values between quotation marks in the given string.

    Args:
    s (str): The input string from which to extract values.

    Returns:
    list: A list of extracted values.
    """
    values = re.findall(r'"([^"]*)"', s)
    return values

# Test cases to verify the correctness of the function
assert extract_quotation('Cortex "A53" Based "multi" tasking "Processor"') == ['A53', 'multi', 'Processor']
assert extract_quotation('Cast your "favorite" entertainment "apps"') == ['favorite', 'apps']
assert extract_quotation('Watch content "4k Ultra HD" resolution with "HDR 10" Support') == ['4k Ultra HD', 'HDR 10']
assert extract_quotation("Watch content '4k Ultra HD' resolution with 'HDR 10' Support") == []
