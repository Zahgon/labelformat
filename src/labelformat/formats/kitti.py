import logging
from argparse import ArgumentParser
from pathlib import Path
from typing import Iterable

from labelformat import utils
from labelformat.cli.registry import Task, cli_register
from labelformat.model.bounding_box import BoundingBox, BoundingBoxFormat
from labelformat.model.category import Category
from labelformat.model.image import Image
from labelformat.model.object_detection import (
    ImageObjectDetection,
    ObjectDetectionInput,
    ObjectDetectionOutput,
    SingleObjectDetection,
)

logger = logging.getLogger(__name__)


@cli_register(format="kitti", task=Task.OBJECT_DETECTION)
class KittiObjectDetectionInput(ObjectDetectionInput):
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(
        self,
        input_folder: Path,
        category_names: str,
        images_rel_path: str = "../images",
    ) -> None:
        self._input_folder = input_folder
        self._images_rel_path = images_rel_path
        self._categories = [
            Category(id=idx, name=name)
            for idx, name in enumerate(category_names.split(","))
        ]

    def get_categories(self) -> Iterable[Category]:
        pass

    def get_images(self) -> Iterable[Image]:
        pass

    def get_labels(self) -> Iterable[ImageObjectDetection]:
        pass


@cli_register(format="kitti", task=Task.OBJECT_DETECTION)
class KittiObjectDetectionOutput(ObjectDetectionOutput):
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(
        self,
        output_folder: Path,
    ) -> None:
        self._output_folder = output_folder

    def save(self, label_input: ObjectDetectionInput) -> None:
        pass
