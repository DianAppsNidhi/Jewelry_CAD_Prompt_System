import numpy as np

def apply_scope(m, stone_count, taper_deg):
    """
    Very basic scope effect: tilts vertices below stone positions
    stone_count: number of stones to scope under
    taper_deg: angle in degrees
    """
    # Simulate by lowering vertices in "stone zones"
    for i in range(len(m.vectors)):
        for j in range(3):
            vertex = m.vectors[i][j]
            # very basic: for demo, lower Z based on taper
            vertex[2] -= taper_deg * 0.01  # small downward effect
    return m