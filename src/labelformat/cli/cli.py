import logging
from argparse import ArgumentParser, Namespace, RawTextHelpFormatter, _ArgumentGroup
from pathlib import Path
from typing import Optional

from labelformat.cli.registry import _REGISTRY, Task
from labelformat.formats import *

logger = logging.getLogger(__name__)
logger.addHandler(logging.StreamHandler())
logger.setLevel(logging.INFO)


def main() -> None:
    pass


def _get_group_args(args: Namespace, group: _ArgumentGroup) -> Namespace:
    pass
