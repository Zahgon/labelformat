from __future__ import annotations

from typing import List, TypedDict

from labelformat.model.binary_mask_segmentation import (
    BinaryMaskSegmentation,
    RLEDecoderEncoder,
)
from labelformat.model.bounding_box import BoundingBox, BoundingBoxFormat
from labelformat.model.multipolygon import MultiPolygon
from labelformat.types import ParseError


class COCOInstanceSegmentationRLE(TypedDict):
    counts: list[int]
    size: list[int]


COCOInstanceSegmentationMultiPolygon = List[List[float]]


def coco_segmentation_to_binary_mask_rle(
    segmentation: COCOInstanceSegmentationRLE, bbox: list[float]
) -> BinaryMaskSegmentation:
    pass


def coco_segmentation_to_multipolygon(
    coco_segmentation: COCOInstanceSegmentationMultiPolygon,
) -> MultiPolygon:
    """Convert COCO segmentation to MultiPolygon."""
    pass


def _multipolygon_to_coco_segmentation(
    multipolygon: MultiPolygon,
) -> COCOInstanceSegmentationMultiPolygon:
    """Convert MultiPolygon to COCO segmentation."""
    pass


def _binary_mask_rle_to_coco_segmentation(
    binary_mask_rle: BinaryMaskSegmentation,
) -> COCOInstanceSegmentationRLE:
    pass


def get_coco_segmentation(
    segmentation: BinaryMaskSegmentation | MultiPolygon,
) -> tuple[
    COCOInstanceSegmentationRLE | COCOInstanceSegmentationMultiPolygon,
    List[float],
    bool,
]:
    """Returns coco segmentation, bbox in xywh format and iscrowd flag for the given segmentation."""
    pass
