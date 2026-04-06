from geometry.dome import apply_dome
from geometry.scope import apply_scope
from stl import mesh
import uuid
import os

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def process_model(input_file, operations):
    m = mesh.Mesh.from_file(input_file)

    for op in operations:
        if op["type"] == "dome":
            m = apply_dome(m, op.get("height_mm",1.0))
        elif op["type"] == "scope":
            m = apply_scope(m,
                            stone_count=op.get("stone_count",3),
                            taper_deg=op.get("taper_deg",15))
        else:
            raise Exception(f"Unsupported operation: {op['type']}")

    output_path = os.path.join(OUTPUT_DIR, f"{uuid.uuid4()}.stl")
    m.save(output_path)
    return output_path