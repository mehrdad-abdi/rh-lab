import re

def extract_quotation(s):
    """
    Extracts values between quotation marks " " from the given string.

    Args:
    s (str): The input string containing quoted values.

    Returns:
    list: A list of quoted values extracted from the input string.
    """
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches

# Test cases
assert extract_quotation('Cortex "A53" Based "multi" tasking "Processor"') == ['A53', 'multi', 'Processor']
assert extract_quotation('Cast your "favorite" entertainment "apps"') == ['favorite', 'apps']
assert extract_quotation('Watch content "4k Ultra HD" resolution with "HDR 10" Support') == ['4k Ultra HD', 'HDR 10']
assert extract_quotation("Watch content '4k Ultra HD' resolution with 'HDR 10' Support") == []
