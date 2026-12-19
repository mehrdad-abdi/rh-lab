import math

def area_tetrahedron(side):
    """
    Calculate the area of a tetrahedron using its side length.
    
    Parameters:
    side (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one triangular face
    face_area = math.sqrt(3) * (side ** 2)
    # Since a tetrahedron has 4 triangular faces
    total_area = 4 * face_area
    return total_area

# Test cases to verify the correctness of the function
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
