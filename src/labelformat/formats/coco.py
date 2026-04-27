from __future__ import annotations

import json
from argparse import ArgumentParser
from pathlib import Path
from typing import Dict, Iterable, List

import fsspec

import labelformat.formats.coco_segmentation_helpers as segmentation_helpers
from labelformat.cli.registry import Task, cli_register
from labelformat.formats.coco_segmentation_helpers import (
    COCOInstanceSegmentationMultiPolygon,
    COCOInstanceSegmentationRLE,
)
from labelformat.model.binary_mask_segmentation import (
    BinaryMaskSegmentation,
    RLEDecoderEncoder,
)
from labelformat.model.bounding_box import BoundingBox, BoundingBoxFormat
from labelformat.model.category import Category
from labelformat.model.image import Image
from labelformat.model.instance_segmentation import (
    ImageInstanceSegmentation,
    InstanceSegmentationInput,
    InstanceSegmentationOutput,
    SingleInstanceSegmentation,
)
from labelformat.model.multipolygon import MultiPolygon
from labelformat.model.object_detection import (
    ImageObjectDetection,
    ObjectDetectionInput,
    ObjectDetectionOutput,
    SingleObjectDetection,
)
from labelformat.types import JsonDict, ParseError, PathLike


class _COCOBaseInput:
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(self, input_file: PathLike) -> None:
        with fsspec.open(str(input_file), mode="r") as file:
            self._data = json.load(file)

    def get_categories(self) -> Iterable[Category]:
        pass

    def get_images(self) -> Iterable[Image]:
        pass


@cli_register(format="coco", task=Task.OBJECT_DETECTION)
class COCOObjectDetectionInput(_COCOBaseInput, ObjectDetectionInput):
    def get_labels(self) -> Iterable[ImageObjectDetection]:
        pass


@cli_register(format="coco", task=Task.INSTANCE_SEGMENTATION)
class COCOInstanceSegmentationInput(_COCOBaseInput, InstanceSegmentationInput):
    def get_labels(self) -> Iterable[ImageInstanceSegmentation]:
        pass


class _COCOBaseOutput:
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(self, output_file: Path) -> None:
        self.output_file = output_file


@cli_register(format="coco", task=Task.OBJECT_DETECTION)
class COCOObjectDetectionOutput(_COCOBaseOutput, ObjectDetectionOutput):
    def save(self, label_input: ObjectDetectionInput) -> None:
        pass


@cli_register(format="coco", task=Task.INSTANCE_SEGMENTATION)
class COCOInstanceSegmentationOutput(_COCOBaseOutput, InstanceSegmentationOutput):
    def save(self, label_input: InstanceSegmentationInput) -> None:
        pass


def _get_output_images_dict(
    images: Iterable[Image],
) -> List[JsonDict]:
    """Get the "images" dict for COCO JSON."""
    pass


def _get_output_categories_dict(
    categories: Iterable[Category],
) -> List[JsonDict]:
    """Get the "categories" dict for COCO JSON."""
    pass
