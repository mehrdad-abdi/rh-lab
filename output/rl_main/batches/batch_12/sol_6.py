import re

def text_match_wordz(text):
  # Define a regular expression pattern to match words containing 'z'
  pattern = r'\b\w*z\w*\b'
  
  # Use the search method to check if the pattern is found in the text
  if re.search(pattern, text):
    return True
  else:
    return False
