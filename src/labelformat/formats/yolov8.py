import logging
from argparse import ArgumentParser
from pathlib import Path
from typing import Iterable, List

import yaml

from labelformat import utils
from labelformat.cli.registry import Task, cli_register
from labelformat.model.bounding_box import BoundingBox, BoundingBoxFormat
from labelformat.model.category import Category
from labelformat.model.image import Image
from labelformat.model.instance_segmentation import (
    ImageInstanceSegmentation,
    InstanceSegmentationInput,
    InstanceSegmentationOutput,
    SingleInstanceSegmentation,
)
from labelformat.model.multipolygon import MultiPolygon, Point
from labelformat.model.object_detection import (
    ImageObjectDetection,
    ObjectDetectionInput,
    ObjectDetectionOutput,
    SingleObjectDetection,
)
from labelformat.utils import IMAGE_EXTENSIONS

logger = logging.getLogger(__name__)


class _YOLOv8BaseInput:
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(self, input_file: Path, input_split: str) -> None:
        self._config_file = input_file
        self._split = input_split
        with self._config_file.open() as file:
            self._config_data = yaml.safe_load(file)

        if self._split not in self._config_data:
            raise ValueError(
                f"Split '{self._split}' not found in config file '{self._config_file}'"
            )

    def get_categories(self) -> Iterable[Category]:
        """Get categories from YOLOv8 config file. Assumes contiguous 0-indexed labels."""
        pass

    def get_images(self) -> Iterable[Image]:
        pass

    def _root_dir(self) -> Path:
        """Return the root directory of the dataset.

        If the config file contains a "path" field, it is used as the root directory (ultralytics format).
        Otherwise, the root directory is the parent of the config file (roboflow format).
        """
        pass

    def _images_dir(self) -> Path:
        """Get images directory from YOLOv8 config file with fallback logic."""
        pass

    def _labels_dir(self) -> Path:
        """Get labels directory from YOLOv8 config file.

        The labels directory is derived from the images directory by replacing
        the first occurrence of 'images' with 'labels'.
        """
        pass


@cli_register(format="yolov8", task=Task.OBJECT_DETECTION)
class YOLOv8ObjectDetectionInput(_YOLOv8BaseInput, ObjectDetectionInput):
    """YOLOv8 format object detection dataset reader.

    Reads object detection annotations from a YOLOv8 dataset structure:
    - data.yaml: Contains dataset configuration and category mapping
    - images/: Contains input images
    - labels/: Contains annotation .txt files with normalized coordinates
    """

    def get_labels(self) -> Iterable[ImageObjectDetection]:
        """Read object detection annotations from YOLOv8 format.

        Each .txt annotation file contains one object per line in format:
        <category_id> <center_x> <center_y> <width> <height>
        where coordinates are normalized to [0,1] range.

        Returns:
            Iterator of ImageObjectDetection containing the image metadata
            and its object annotations with absolute pixel coordinates.
        """
        pass


@cli_register(format="yolov8", task=Task.INSTANCE_SEGMENTATION)
class YOLOv8InstanceSegmentationInput(_YOLOv8BaseInput, InstanceSegmentationInput):
    def get_labels(self) -> Iterable[ImageInstanceSegmentation]:
        pass


class _YOLOv8BaseOutput:
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(
        self,
        output_file: Path,
        output_split: str,
    ) -> None:
        self._output_file = output_file
        self._output_split = output_split


@cli_register(format="yolov8", task=Task.OBJECT_DETECTION)
class YOLOv8ObjectDetectionOutput(_YOLOv8BaseOutput, ObjectDetectionOutput):
    def save(self, label_input: ObjectDetectionInput) -> None:
        # Write config file.
        pass


@cli_register(format="yolov8", task=Task.INSTANCE_SEGMENTATION)
class YOLOv8InstanceSegmentationOutput(_YOLOv8BaseOutput, InstanceSegmentationOutput):
    def save(self, label_input: InstanceSegmentationInput) -> None:
        # Write config file.
        pass


def _save_dataset_yaml(
    output_file: Path,
    output_split: str,
    categories: List[Category],
) -> None:
    pass


def _multipolygon_to_polygon(
    multipolygon: MultiPolygon,
) -> List[Point]:
    """Convert MultiPolygon to polygon.

    YOLOv8 segmentation format only supports single polygons. To convert
    MultiPolygon to a single polygon, we take the first point of every polygon
    and create a zero-width link with the first point of the next polygon.

    Note: This approach might create self-intersecting polygons and may cause issues
    e.g. if the representation mixes clockwise and counter-clockwise polygons.
    """
    pass
