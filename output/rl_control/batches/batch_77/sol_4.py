import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.

    Args:
    side_length (float): The length of a side of the tetrahedron.

    Returns:
    float: The surface area of the tetrahedron.
    """
    # Calculate the area of one of the equilateral triangles that make up the tetrahedron
    area_of_triangle = (math.sqrt(3) / 4) * (side_length ** 2)
    # Tetrahedron has 4 such triangles
    total_surface_area = 4 * area_of_triangle
    return total_surface_area
