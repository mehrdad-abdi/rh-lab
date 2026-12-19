import re

def extract_quotation(input_string):
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, input_string)
    return matches

# Check function with provided data points
def check_function():
    assert extract_quotation('Cortex "A53" Based "multi" tasking "Processor"') == ['A53', 'multi', 'Processor']
    assert extract_quotation('Cast your "favorite" entertainment "apps"') == ['favorite', 'apps']
    assert extract_quotation('Watch content "4k Ultra HD" resolution with "HDR 10" Support') == ['4k Ultra HD', 'HDR 10']
    assert extract_quotation("Watch content '4k Ultra HD' resolution with 'HDR 10' Support") == []
    print("All tests passed!")

check_function()
