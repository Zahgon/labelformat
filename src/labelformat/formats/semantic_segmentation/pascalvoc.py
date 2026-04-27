"""Pascal VOC semantic segmentation input and output.

Assumptions:
- Masks live under a separate directory mirroring the images directory structure.
- For each image at ``images_dir/<rel>.ext``, the mask is at ``masks_dir/<rel>.png``.
- Masks are PNGs with pixel values equal to class IDs.
"""

from __future__ import annotations

import json
import posixpath
from argparse import ArgumentParser
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

import numpy as np
from fsspec.core import url_to_fs
from numpy.typing import NDArray
from PIL import Image as PILImage
from PIL import ImageDraw

from labelformat import utils
from labelformat.cli.registry import Task, cli_register
from labelformat.model.binary_mask_segmentation import BinaryMaskSegmentation
from labelformat.model.category import Category
from labelformat.model.image import Image
from labelformat.model.instance_segmentation import (
    ImageInstanceSegmentation,
    InstanceSegmentationInput,
    InstanceSegmentationOutput,
    SingleInstanceSegmentation,
)
from labelformat.model.multipolygon import MultiPolygon
from labelformat.model.semantic_segmentation import SemanticSegmentationMask
from labelformat.types import PathLike

"""TODO(Malte, 11/2025):
Support what is already supported in LightlyTrain. https://docs.lightly.ai/train/stable/semantic_segmentation.html#data
Support using a template against the image filepath. https://docs.lightly.ai/train/stable/semantic_segmentation.html#using-a-template-against-the-image-filepath
Support using multi-channel masks. https://docs.lightly.ai/train/stable/semantic_segmentation.html#using-multi-channel-masks
Support optional ignore_classes: list[int] that should be ignored during training. https://docs.lightly.ai/train/stable/semantic_segmentation.html#specify-training-classes
Support merging multiple labels into one class during training. https://docs.lightly.ai/train/stable/semantic_segmentation.html#specify-training-classes
"""


@dataclass
class PascalVOCSemanticSegmentationInput(InstanceSegmentationInput):
    """Pascal VOC semantic segmentation input format."""

    _images_dir: PathLike
    _masks_dir: PathLike
    _filename_to_image: dict[str, Image]
    _categories: list[Category]

    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        # TODO(Michal, 01/2026): Implement when needed.
        raise NotImplementedError()

    @classmethod
    def from_dirs(
        cls,
        images_dir: PathLike,
        masks_dir: PathLike,
        class_id_to_name: Mapping[int, str],
    ) -> "PascalVOCSemanticSegmentationInput":
        """Create a PascalVOCSemanticSegmentationInput from directory pairs.

        Args:
            images_dir: Root directory or URI containing images (nested structure allowed).
            masks_dir: Root directory or URI containing PNG masks mirroring images
                structure.
            class_id_to_name: Mapping of class_id -> class name, with integer keys.

        Raises:
            ValueError: If directories are invalid, a mask is missing or not PNG,
                        or if class_id keys cannot be parsed as integers.
        """
        pass

    def get_categories(self) -> Iterable[Category]:
        pass

    def get_images(self) -> Iterable[Image]:
        pass

    def get_labels(self) -> Iterable[ImageInstanceSegmentation]:
        """Get semantic segmentation labels.

        Yields an object per image, with one binary mask per category present in the mask.
        The order of objects is sorted by category ID. Reuses the ImageInstanceSegmentation
        as the return type for convenience.
        """
        pass

    def _get_mask(self, image_filepath: str) -> SemanticSegmentationMask:
        # Validate image exists in our index.
        pass


@cli_register(format="pascalvoc", task=Task.INSTANCE_SEGMENTATION)
class PascalVOCSemanticSegmentationOutput(InstanceSegmentationOutput):
    """Pascal VOC semantic segmentation output format.

    Saves one semantic PNG mask per image to
    ``<output_folder>/<masks_folder_name>/...`` and stores the class mapping as JSON in
    ``<output_folder>/<class_map_filename>``.
    """

    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(
        self,
        output_folder: Path,
        masks_folder_name: str = "SegmentationClass",
        class_map_filename: str = "class_id_to_name.json",
        background_class_id: int = 0,
    ) -> None:
        if background_class_id < 0 or background_class_id > 255:
            raise ValueError(
                "background_class_id must be in [0,255] for Pascal VOC export."
            )

        self._output_folder = output_folder
        self._masks_folder_name = masks_folder_name
        self._class_map_filename = class_map_filename
        self._background_class_id = background_class_id

    def save(self, label_input: InstanceSegmentationInput) -> None:
        pass


def _get_category_id_to_name(
    categories: Iterable[Category], background_class_id: int
) -> dict[int, str]:
    """Build class-id mapping and validate duplicates."""
    pass


def _segmentation_to_binary_mask(
    segmentation: BinaryMaskSegmentation | MultiPolygon, image: Image
) -> NDArray[np.bool_]:
    pass


def _multipolygon_to_binary_mask(
    multipolygon: MultiPolygon, width: int, height: int
) -> NDArray[np.uint8]:
    pass


def _pascal_voc_palette() -> list[int]:
    """Build the standard Pascal VOC palette (256 colors, RGB triples)."""
    palette = [0] * (256 * 3)
    for class_id in range(256):
        label = class_id
        red = 0
        green = 0
        blue = 0
        bit_index = 0
        while label:
            red |= ((label >> 0) & 1) << (7 - bit_index)
            green |= ((label >> 1) & 1) << (7 - bit_index)
            blue |= ((label >> 2) & 1) << (7 - bit_index)
            bit_index += 1
            label >>= 3
        palette[(class_id * 3) : (class_id * 3 + 3)] = [red, green, blue]
    return palette


_PASCAL_VOC_PALETTE = _pascal_voc_palette()


def _save_mask(mask_path: Path, mask: NDArray[np.int_]) -> None:
    pass


def _validate_mask(
    image_obj: Image, mask_np: NDArray[np.int_], valid_class_ids: set[int]
) -> None:
    """Validate a semantic segmentation mask against an image and categories.

    Args:
        image_obj: The image metadata with filename, width, and height used for shape validation.
        mask_np: The mask as a 2D numpy array with integer class IDs.
        valid_class_ids: The set of allowed class IDs that may appear in the mask.

    Raises:
        ValueError: If the mask is not 2D, does not match the image size, or contains
            class IDs not present in `valid_class_ids`.
    """
    pass
