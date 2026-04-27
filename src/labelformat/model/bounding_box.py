from dataclasses import dataclass
from enum import Enum
from typing import List

from labelformat.model.category import Category


class BoundingBoxFormat(Enum):
    XYXY = "xyxy"
    XYWH = "xywh"
    CXCYWH = "cxcywh"


@dataclass(frozen=True)
class BoundingBox:
    xmin: float
    ymin: float
    xmax: float
    ymax: float

    @staticmethod
    def from_format(
        bbox: List[float],
        format: BoundingBoxFormat,
    ) -> "BoundingBox":
        """Create a bounding box from a list of floats and a format.

        We assume all bounding box coordinates are in pixel coordinates and are
        NOT normalized between 0 and 1.

        Args:
            bbox (List[float]): A list of floats representing the bounding box.
            format (BoundingBoxFormat): The format of the bounding box.
        """
        pass

    def to_format(self, format: BoundingBoxFormat) -> List[float]:
        pass
