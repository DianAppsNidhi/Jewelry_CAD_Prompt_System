from stl import mesh
import numpy as np

def apply_dome(m, height_mm):
    """
    Simple dome: moves vertices upward by height, with curvature
    """
    center = np.mean(m.vectors.reshape(-1,3), axis=0)
    for i in range(len(m.vectors)):
        for j in range(3):
            vertex = m.vectors[i][j]
            dist = np.linalg.norm(vertex[:2] - center[:2])
            vertex[2] += height_mm * np.exp(-dist/50)  # smooth dome falloff
    return m