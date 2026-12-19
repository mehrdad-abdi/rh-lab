import math

def find_Volume(base, height, depth):
    """
    Calculate the volume of a triangular prism.
    
    Parameters:
    - base (float): The length of the base of the triangular face.
    - height (float): The height of the triangular face.
    - depth (float): The depth of the prism.
    
    Returns:
    - float: The volume of the triangular prism.
    """
    return (base * height * depth) / 2
