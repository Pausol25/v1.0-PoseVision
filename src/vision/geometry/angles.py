import numpy as np
from numpy.typing import ArrayLike


class GeometryUtils:
    """Utilidades geométricas reutilizables para cálculos de pose."""

    @staticmethod
    def angle_between(a: ArrayLike, b: ArrayLike, c: ArrayLike) -> float:
        a = np.array(a, dtype=float)
        b = np.array(b, dtype=float)
        c = np.array(c, dtype=float)

        ba = a - b
        bc = c - b

        ba_norm = np.linalg.norm(ba)
        bc_norm = np.linalg.norm(bc)
        if ba_norm == 0 or bc_norm == 0:
            raise ValueError("Cannot calculate an angle with coincident points.")

        cosine_angle = np.dot(ba, bc) / (ba_norm * bc_norm)
        cosine_angle = np.clip(cosine_angle, -1.0, 1.0)
        return float(np.degrees(np.arccos(cosine_angle)))

    @staticmethod
    def distance(a: ArrayLike, b: ArrayLike) -> float:
        a = np.array(a, dtype=float)
        b = np.array(b, dtype=float)
        return float(np.linalg.norm(a - b))
