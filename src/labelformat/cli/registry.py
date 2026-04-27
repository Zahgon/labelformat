from dataclasses import dataclass
from enum import Enum
from typing import Callable, Dict, Type

from labelformat.model.instance_segmentation import (
    InstanceSegmentationInput,
    InstanceSegmentationOutput,
)
from labelformat.model.object_detection import (
    ObjectDetectionInput,
    ObjectDetectionOutput,
)


class Task(Enum):
    INSTANCE_SEGMENTATION = "instance-segmentation"
    OBJECT_DETECTION = "object-detection"


@dataclass
class Registry:
    input: Dict[Task, Dict[str, Type]]  # type: ignore[type-arg]
    output: Dict[Task, Dict[str, Type]]  # type: ignore[type-arg]


_REGISTRY = Registry(
    input={task: {} for task in Task}, output={task: {} for task in Task}
)


def cli_register(format: str, task: Task) -> Callable[[Type], Type]:  # type: ignore[type-arg]
    def decorator(cls: Type) -> Type:  # type: ignore[type-arg]
        pass

    return decorator
