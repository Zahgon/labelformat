import copy
import json
from argparse import ArgumentParser
from pathlib import Path
from typing import Any, Dict, Iterable, List, Sequence

from labelformat import utils
from labelformat.cli.registry import Task, cli_register
from labelformat.errors import LabelWithoutImageError
from labelformat.model.bounding_box import BoundingBox, BoundingBoxFormat
from labelformat.model.category import Category
from labelformat.model.image import Image
from labelformat.model.object_detection import (
    ImageObjectDetection,
    ObjectDetectionInput,
    ObjectDetectionOutput,
    SingleObjectDetection,
)


@cli_register(format="lightly", task=Task.OBJECT_DETECTION)
class LightlyObjectDetectionInput(ObjectDetectionInput):
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(
        self,
        input_folder: Path,
        images_rel_path: str = "../images",
        skip_labels_without_image: bool = False,
    ) -> None:
        self._input_folder = input_folder
        self._images_rel_path = images_rel_path
        self._skip_labels_without_image = skip_labels_without_image
        self._categories = self._get_categories()

    def get_categories(self) -> Iterable[Category]:
        pass

    def get_images(self) -> Iterable[Image]:
        pass

    def get_labels(self) -> Iterable[ImageObjectDetection]:
        pass

    def _get_categories(self) -> Sequence[Category]:
        pass


@cli_register(format="lightly", task=Task.OBJECT_DETECTION)
class LightlyObjectDetectionOutput(ObjectDetectionOutput):
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(self, output_folder: Path) -> None:
        self._output_folder = output_folder

    def save(self, label_input: ObjectDetectionInput) -> None:
        pass
