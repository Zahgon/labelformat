import json
import logging
import re
from argparse import ArgumentParser
from enum import Enum
from pathlib import Path
from typing import Dict, Iterable, List, Optional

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
from labelformat.types import JsonDict, ParseError

logger = logging.getLogger(__name__)


class FilenameKeyOption(Enum):
    GLOBAL_KEY = "global_key"
    EXTERNAL_ID = "external_id"
    ID = "id"

    def __str__(self) -> str:
        """Required for a user-friendly string representation for the CLI."""
        return self.value


@cli_register(format="labelbox", task=Task.OBJECT_DETECTION)
class LabelboxObjectDetectionInput(ObjectDetectionInput):
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(
        self,
        input_file: Path,
        category_names: str,
        filename_key: FilenameKeyOption = FilenameKeyOption.GLOBAL_KEY,
    ) -> None:
        self._input_file = input_file
        self._categories = [
            Category(id=idx, name=name)
            for idx, name in enumerate(category_names.split(","))
        ]
        self._filename_key = filename_key

    def get_categories(self) -> Iterable[Category]:
        pass

    def get_images(self) -> Iterable[Image]:
        pass

    def get_labels(self) -> Iterable[ImageObjectDetection]:
        pass


def _parse_data_row(
    category_name_to_category: Dict[str, Category],
    image_id: int,
    data_row: JsonDict,
    filename_key: FilenameKeyOption,
) -> ImageObjectDetection:
    pass


def _has_illegal_char(filename: str) -> bool:
    """Checks if filename contains illegal characters for filenames"""
    pass


def _image_from_data_row(
    image_id: int, data_row: JsonDict, filename_key: FilenameKeyOption
) -> Image:
    pass


def _objects_from_data_row(
    category_name_to_category: Dict[str, Category],
    data_row: JsonDict,
) -> List[SingleObjectDetection]:
    pass
