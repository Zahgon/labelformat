from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

from labelformat.model.bounding_box import BoundingBox


@dataclass(frozen=True)
class BinaryMaskSegmentation:
    """
    A binary mask.
    Internally, the mask is represented as a run-length encoding (RLE) format.
    """

    _rle_row_wise: list[int]
    width: int
    height: int
    bounding_box: BoundingBox

    @classmethod
    def from_binary_mask(
        cls, binary_mask: NDArray[np.int_], bounding_box: BoundingBox
    ) -> "BinaryMaskSegmentation":
        """
        Create a BinaryMaskSegmentation instance from a binary mask (2D numpy array)
        by converting it to RLE format.
        """
        pass

    @classmethod
    def from_rle(
        cls,
        rle_row_wise: list[int],
        width: int,
        height: int,
        bounding_box: BoundingBox | None = None,
    ) -> "BinaryMaskSegmentation":
        """
        Create a BinaryMaskSegmentation instance from row-wise RLE format.
        """
        pass

    def get_binary_mask(self) -> NDArray[np.int_]:
        """
        Get the binary mask (2D numpy array) from the RLE format.
        """
        pass

    def get_rle(self) -> list[int]:
        """
        Get the run-length encoding (RLE) of the binary mask in row-wise format.

        The first element corresponds to the number of 0s at the start of the mask.
        If the mask starts with a 1, the first element will be 0. No other zeros can appear.
        """
        pass


class RLEDecoderEncoder:
    """
    A class for encoding and decoding binary masks using run-length encoding (RLE).
    This class provides methods to encode a binary mask into RLE format and
    decode an RLE list back into a binary mask.

    The encoding and decoding can be done both row-wise and column-wise.

    Example:
        Consider a binary mask of shape 2x4:
            [[0, 1, 1, 0],
             [1, 1, 1, 1]]
        Row-wise RLE: [1, 2, 1, 4]
        Column-wise RLE: [1, 5, 1, 1]
    """

    @staticmethod
    def encode_row_wise_rle(binary_mask: NDArray[np.int_]) -> list[int]:
        # Encodes a binary mask using row-major order.
        pass

    @staticmethod
    def encode_column_wise_rle(binary_mask: NDArray[np.int_]) -> list[int]:
        # Encodes a binary mask using column-major order.
        pass

    @staticmethod
    def decode_row_wise_rle(
        rle: list[int], height: int, width: int
    ) -> NDArray[np.int_]:
        # Decodes a row-major run-length encoded list into a 2D binary mask.
        pass

    @staticmethod
    def decode_column_wise_rle(
        rle: list[int], height: int, width: int
    ) -> NDArray[np.int_]:
        # Decodes a column-major run-length encoded list into a 2D binary mask.
        pass


def _compute_bbox_from_rle(
    rle_row_wise: list[int], width: int, height: int
) -> BoundingBox:
    """Compute bounding box from row-wise RLE.

    Scans through the RLE and tracks the min/max x/y coordinates of the '1' pixels.
    The time complexity is O(len(rle_row_wise)).
    """
    pass
