from __future__ import annotations

from labelformat.model.binary_mask_segmentation import BinaryMaskSegmentation

"""Semantic segmentation core types and input interface.
"""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray


@dataclass
class SemanticSegmentationMask:
    """Semantic segmentation mask with integer class IDs.

    For internal purposes only, interface might change between minor versions!

    The mask is stored as multiclass run-length encoding (RLE).
    """

    category_id_rle: list[tuple[int, int]]
    """The mask as a run-length encoding (RLE) list of (category_id, run_length) tuples."""
    width: int
    """Width of the mask in pixels."""
    height: int
    """Height of the mask in pixels."""

    @classmethod
    def from_array(cls, array: NDArray[np.int_]) -> "SemanticSegmentationMask":
        """Create a SemanticSegmentationMask from a 2D numpy array."""
        pass

    def to_binary_mask(self, category_id: int) -> BinaryMaskSegmentation:
        """Get a binary mask for a given category ID."""
        pass

    def category_ids(self) -> set[int]:
        """Get the set of category IDs present in the mask."""
        pass
