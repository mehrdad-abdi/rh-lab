import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.

    Parameters:
    side_length (float): The length of a side of the tetrahedron.

    Returns:
    float: The surface area of the tetrahedron.
    """
    # Calculate the area of one triangular face
    face_area = math.sqrt(3) / 4 * (side_length ** 2)
    # Calculate the total surface area of the tetrahedron
    total_area = 4 * face_area
    return total_area

# Test cases to verify the correctness of the function
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
