from dataclasses import dataclass
from typing import List, Tuple

from labelformat.model.bounding_box import BoundingBox

Point = Tuple[float, float]


@dataclass(frozen=True)
class MultiPolygon:
    """MultiPolygon for instance segmentation.

    We assume all bounding box coordinates are in pixel coordinates and are
    NOT normalized between 0 and 1.
    """

    polygons: List[List[Point]]

    def bounding_box(self) -> BoundingBox:
        """Get the bounding box of this MultiPolygon."""
        pass
