"""Support for image/mask pair input format for instance segmentation."""

from __future__ import annotations

from argparse import ArgumentParser
from pathlib import Path
from typing import Iterable, List, Literal, Union

from labelformat.cli.registry import Task, cli_register
from labelformat.mask_utils import (
    binarize_mask,
    extract_instance_masks,
    mask_to_binary_mask_segmentation,
    mask_to_multipolygon,
    match_image_mask_pairs,
)
from labelformat.model.binary_mask_segmentation import BinaryMaskSegmentation
from labelformat.model.category import Category
from labelformat.model.image import Image
from labelformat.model.instance_segmentation import (
    ImageInstanceSegmentation,
    InstanceSegmentationInput,
    SingleInstanceSegmentation,
)
from labelformat.model.multipolygon import MultiPolygon
from labelformat.utils import get_image_dimensions


@cli_register(format="maskpair", task=Task.INSTANCE_SEGMENTATION)
class MaskPairInstanceSegmentationInput(InstanceSegmentationInput):
    """Input format for image/mask pairs for instance segmentation.

    This format loads images and corresponding binary masks, converts masks to
    instance segmentations by finding connected components, and outputs in the
    standard labelformat representation.
    """

    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(
        self,
        image_glob: str,
        mask_glob: str,
        base_path: Path = Path("."),
        pairing_mode: Literal["stem", "regex", "index"] = "stem",
        category_names: str = "object",
        threshold: int = -1,
        min_area: float = 10.0,
        morph_open: int = 0,
        morph_close: int = 0,
        segmentation_type: Literal["polygon", "rle"] = "polygon",
        approx_epsilon: float = 0.0,
    ) -> None:
        self._image_glob = image_glob
        self._mask_glob = mask_glob
        self._base_path = Path(base_path)
        self._pairing_mode = pairing_mode
        self._threshold = None if threshold < 0 else threshold
        self._min_area = min_area
        self._morph_open = morph_open
        self._morph_close = morph_close
        self._segmentation_type = segmentation_type
        self._approx_epsilon = approx_epsilon

        # Parse category names
        self._categories = []
        for i, name in enumerate(category_names.split(",")):
            self._categories.append(Category(id=i, name=name.strip()))

        # Find and validate image/mask pairs
        self._image_mask_pairs = match_image_mask_pairs(
            image_glob=image_glob,
            mask_glob=mask_glob,
            base_path=self._base_path,
            pairing_mode=pairing_mode,
        )

    def get_categories(self) -> Iterable[Category]:
        """Get the categories for this dataset."""
        pass

    def get_images(self) -> Iterable[Image]:
        """Get images from the image/mask pairs."""
        pass

    def get_labels(self) -> Iterable[ImageInstanceSegmentation]:
        """Get instance segmentation labels by processing mask images."""
        pass
