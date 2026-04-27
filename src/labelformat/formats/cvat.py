import logging
from argparse import ArgumentParser
from enum import Enum
from pathlib import Path
from typing import Dict, Iterable, List, Literal, Optional

from pydantic_xml import BaseXmlModel, attr, element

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


# The following Pydantic XML models describe the structure of CVAT XML files.
class CVATLabel(BaseXmlModel, tag="label", search_mode="unordered"):
    name: str = element()


class CVATLabels(BaseXmlModel, tag="labels", search_mode="unordered"):
    label_list: List[CVATLabel] = element(tag="label")


class CVATTask(BaseXmlModel, tag="task", search_mode="unordered"):
    labels: Optional[CVATLabels] = element(tag="labels")


class CVATJob(BaseXmlModel, tag="job", search_mode="unordered"):
    labels: Optional[CVATLabels] = element(tag="labels")


class CVATProject(BaseXmlModel, tag="project", search_mode="unordered"):
    labels: Optional[CVATLabels] = element(tag="labels")


class CVATMeta(BaseXmlModel, tag="meta", search_mode="unordered"):
    task: Optional[CVATTask] = element(default=None)
    job: Optional[CVATJob] = element(default=None)
    project: Optional[CVATProject] = element(default=None)


class CVATBox(BaseXmlModel, tag="box", search_mode="unordered"):
    label: str = attr()
    xtl: float = attr()
    ytl: float = attr()
    xbr: float = attr()
    ybr: float = attr()


class CVATImage(BaseXmlModel, tag="image", search_mode="unordered"):
    id: int = attr()
    name: str = attr()  # Filename
    width: int = attr()
    height: int = attr()
    boxes: List[CVATBox] = element(tag="box", default=[])


class CVATAnnotations(BaseXmlModel, tag="annotations", search_mode="unordered"):
    meta: CVATMeta = element()
    images: List[CVATImage] = element(tag="image", default=[])


class _CVATBaseInput:
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(self, input_file: Path) -> None:
        xml_text = input_file.read_text()
        try:
            self._data = CVATAnnotations.from_xml(xml_text)
        except Exception as ex:
            raise ValueError(f"Could not parse XML file {input_file}: {ex}") from ex

    def get_categories(self) -> Iterable["Category"]:
        pass

    def get_images(self) -> Iterable["Image"]:
        pass


@cli_register(format="cvat", task=Task.OBJECT_DETECTION)
class CVATObjectDetectionInput(_CVATBaseInput, ObjectDetectionInput):
    def get_labels(self) -> Iterable["ImageObjectDetection"]:
        pass


class AnnotationScope(Enum):
    TASK = "task"
    JOB = "job"
    PROJECT = "project"

    @staticmethod
    def allowed_values() -> str:
        pass


class _CVATBaseOutput:
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(
        self,
        output_folder: Path,
        output_annotation_scope: Literal["task", "job", "project"] = "task",
    ) -> None:
        try:
            self._annotation_scope = AnnotationScope(output_annotation_scope)
        except ValueError:
            raise ValueError(
                f"annotation_scope must be one of the allowed values: {AnnotationScope.allowed_values()}"
            )
        self._output_folder = output_folder


@cli_register(format="cvat", task=Task.OBJECT_DETECTION)
class CVATObjectDetectionOutput(_CVATBaseOutput, ObjectDetectionOutput):
    def save(self, label_input: ObjectDetectionInput) -> None:
        pass
