import re

def extract_quotation(s):
    pattern = r'"([^"]*)"'
    matches = re.findall(pattern, s)
    return matches

# Check function to verify the correctness of the solution
def check_extract_quotation():
    assert extract_quotation('Cortex "A53" Based "multi" tasking "Processor"') == ['A53', 'multi', 'Processor']
    assert extract_quotation('Cast your "favorite" entertainment "apps"') == ['favorite', 'apps']
    assert extract_quotation('Watch content "4k Ultra HD" resolution with "HDR 10" Support') == ['4k Ultra HD', 'HDR 10']
    assert extract_quotation("Watch content '4k Ultra HD' resolution with 'HDR 10' Support") == []
    print("All tests passed!")

# Run the check function
check_extract_quotation()
