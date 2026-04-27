from __future__ import annotations

import json
from argparse import ArgumentParser
from pathlib import Path
from typing import Dict, Iterable, List, cast

import labelformat.formats.coco_segmentation_helpers as segmentation_helpers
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
from labelformat.model.instance_segmentation_track import (
    InstanceSegmentationTrackInput,
    InstanceSegmentationTrackOutput,
    SingleInstanceSegmentationTrack,
    VideoInstanceSegmentationTrack,
)
from labelformat.model.multipolygon import MultiPolygon
from labelformat.model.object_detection_track import (
    ObjectDetectionTrackInput,
    SingleObjectDetectionTrack,
    VideoObjectDetectionTrack,
)
from labelformat.model.video import Video
from labelformat.types import JsonDict


class _YouTubeVISBaseInput:
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(self, input_file: Path) -> None:
        with input_file.open() as file:
            self._data = json.load(file)

    def get_categories(self) -> Iterable[Category]:
        pass

    def get_videos(self) -> Iterable[Video]:
        pass


class YouTubeVISObjectDetectionTrackInput(
    _YouTubeVISBaseInput, ObjectDetectionTrackInput
):
    def get_labels(self) -> Iterable[VideoObjectDetectionTrack]:
        pass


class YouTubeVISInstanceSegmentationTrackInput(
    _YouTubeVISBaseInput, InstanceSegmentationTrackInput
):
    def get_labels(self) -> Iterable[VideoInstanceSegmentationTrack]:
        pass


class _YouTubeVISBaseOutput:
    @staticmethod
    def add_cli_arguments(parser: ArgumentParser) -> None:
        pass

    def __init__(self, output_file: Path) -> None:
        self.output_file = output_file


class YouTubeVISInstanceSegmentationTrackOutput(
    _YouTubeVISBaseOutput, InstanceSegmentationTrackOutput
):
    def save(self, label_input: InstanceSegmentationTrackInput) -> None:
        pass


def _get_output_videos_dict(videos: Iterable[Video]) -> List[JsonDict]:
    """Get the 'videos' list for YouTube-VIS JSON."""
    pass


def _get_output_categories_dict(
    categories: Iterable[Category],
) -> List[JsonDict]:
    """Get the 'categories' list for YouTube-VIS JSON."""
    pass


def _get_output_annotations_dict(
    labels: Iterable[VideoInstanceSegmentationTrack],
) -> List[JsonDict]:
    """Get the 'annotations' list for YouTube-VIS JSON."""
    pass


def _get_object_track_boxes(
    ann: JsonDict,
) -> list[BoundingBox | None]:
    pass


def _get_object_track_segmentations(
    ann: JsonDict,
) -> list[MultiPolygon | BinaryMaskSegmentation | None]:
    pass
