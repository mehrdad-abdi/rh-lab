def find_Volume(base, height, prism_height):
    # Calculate the area of the base triangle
    base_area = (base * height) / 2
    
    # Calculate the volume of the prism
    volume = base_area * prism_height
    
    return volume
