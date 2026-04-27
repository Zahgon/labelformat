import logging
import xml.etree.ElementTree as ET
from argparse import ArgumentParser
from pathlib import Path
from typing import Dict, Iterable, List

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
from labelformat.types import ParseError

logger = logging.getLogger(__name__)


@cli_register(format="pascalvoc", task=Task.OBJECT_DETECTION)
class PascalVOCObjectDetectionInput(ObjectDetectionInput):
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(self, input_folder: Path, category_names: str) -> None:
        if not input_folder.is_dir():
            raise ValueError(f"Input folder '{input_folder}' is not a directory.")
        self._input_folder = input_folder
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


@cli_register(format="pascalvoc", task=Task.OBJECT_DETECTION)
class PascalVOCObjectDetectionOutput(ObjectDetectionOutput):
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(self, output_folder: Path) -> None:
        self._output_folder = output_folder

    def save(self, label_input: ObjectDetectionInput) -> None:
        # Write config file.
        pass


def _parse_image(image_id: int, xml_root: ET.Element) -> Image:
    pass


def _parse_objects(
    category_name_to_category: Dict[str, Category], xml_root: ET.Element
) -> List[SingleObjectDetection]:
    pass


def _xml_find_or_raise(elem: ET.Element, path: str) -> ET.Element:
    pass


def _xml_text_or_raise(elem: ET.Element) -> str:
    pass


def _create_annotation(
    label: ImageObjectDetection,
    folder_name: str,
) -> ET.Element:
    pass
