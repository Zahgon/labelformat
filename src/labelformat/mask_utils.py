"""Mask utilities implemented with Pillow and NumPy, without OpenCV."""

from pathlib import Path
from typing import Generator, List, Tuple, Union

import numpy as np
from numpy.typing import NDArray
from PIL import Image, ImageFilter

from labelformat.model.binary_mask_segmentation import BinaryMaskSegmentation
from labelformat.model.bounding_box import BoundingBox, BoundingBoxFormat
from labelformat.model.multipolygon import MultiPolygon

# Copied from OpenCV and then vibe-translated to using only numpy.
# --- I/O and thresholding ---


def _read_grayscale(mask_path: Path) -> NDArray[np.uint8]:
    pass


def _otsu_threshold(img: NDArray[np.uint8]) -> int:
    pass


def _apply_threshold(
    img: NDArray[np.uint8], threshold: Union[int, None]
) -> NDArray[np.uint8]:
    pass


def _ensure_odd(n: int) -> int:
    pass


def _morph_open_close(
    binary: NDArray[np.uint8], morph_open: int, morph_close: int
) -> NDArray[np.uint8]:
    pass


def binarize_mask(
    mask_path: Path,
    threshold: Union[int, None] = None,
    morph_open: int = 0,
    morph_close: int = 0,
) -> NDArray[np.uint8]:
    """Read an image, produce a 0 or 1 mask, and apply optional morphology."""
    pass


# --- Connected components (8-connectivity) ---


def _uf_find(par: List[int], x: int) -> int:
    pass


def _uf_union(par: List[int], a: int, b: int) -> None:
    pass


def _connected_components(
    binary_mask: NDArray[np.uint8], connectivity: int = 8
) -> Tuple[int, NDArray[np.int32]]:
    pass


def extract_instance_masks(binary_mask: NDArray[np.uint8]) -> List[NDArray[np.uint8]]:
    """Split a binary mask into 8-connected components."""
    pass


# --- Contour tracing for polygons (preserves concavities) ---


def _rdp(points: NDArray[np.float32], epsilon: float) -> NDArray[np.float32]:
    pass


def _find_boundary_pixels(binary_mask: NDArray[np.uint8]) -> NDArray[np.uint8]:
    pass


def _trace_outer_contour(binary_mask: NDArray[np.uint8]) -> List[Tuple[float, float]]:
    pass


def mask_to_multipolygon(
    binary_mask: NDArray[np.uint8], approx_epsilon: float = 0.0
) -> MultiPolygon:
    """Trace the outer contour of a single instance mask and return a polygon.

    If you need holes, use RLE based segmentation instead.
    """
    pass


def mask_to_binary_mask_segmentation(
    binary_mask: NDArray[np.uint8],
) -> BinaryMaskSegmentation:
    pass


def match_image_mask_pairs(
    image_glob: str,
    mask_glob: str,
    base_path: Path,
    pairing_mode: str = "stem",
) -> List[Tuple[Path, Path]]:
    """Match image files to mask files using a pairing strategy."""
    pass
