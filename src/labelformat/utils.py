import logging
import posixpath
from pathlib import Path, PurePosixPath
from typing import Iterable, Tuple
from urllib.parse import urlsplit

import fsspec
import PIL.Image
from fsspec.core import url_to_fs

from labelformat.model.image import Image
from labelformat.types import PathLike

logger = logging.getLogger(__name__)

IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".ppm",
    ".bmp",
    ".pgm",
    ".tif",
    ".tiff",
    ".webp",
}

# JPEG SOF (Start of Frame) markers that contain image dimensions.
# Excludes 0xC4 (DHT - Define Huffman Table) and 0xC8 (JPG reserved).
# List from https://www.disktuna.com/list-of-jpeg-markers/
JPEG_SOF_MARKERS = {
    0xC0,  # SOF0 - Baseline DCT
    0xC1,  # SOF1 - Extended Sequential DCT
    0xC2,  # SOF2 - Progressive DCT
    0xC3,  # SOF3 - Lossless (sequential)
    0xC5,  # SOF5 - Differential sequential DCT
    0xC6,  # SOF6 - Differential progressive DCT
    0xC7,  # SOF7 - Differential lossless (sequential)
    0xC9,  # SOF9 - Extended sequential DCT, Arithmetic coding
    0xCA,  # SOF10 - Progressive DCT, Arithmetic coding
    0xCB,  # SOF11 - Lossless (sequential), Arithmetic coding
    0xCD,  # SOF13 - Differential sequential DCT, Arithmetic coding
    0xCE,  # SOF14 - Differential progressive DCT, Arithmetic coding
    0xCF,  # SOF15 - Differential lossless (sequential), Arithmetic coding
}


class ImageDimensionError(Exception):
    """Raised when unable to extract image dimensions using fast methods."""

    pass


def _path_suffix(path: PathLike) -> str:
    pass


def _relative_path(path: str, root: str) -> str:
    pass


def get_jpeg_dimensions(file_path: PathLike) -> Tuple[int, int]:
    """Try to efficiently get JPEG dimensions from file headers without decoding the image.

    This method reads only the JPEG file headers looking for the Start Of Frame (SOFn)
    marker which contains the dimensions. This is much faster than decoding the entire
    image as it:
    - Only reads the file headers (typically a few KB) instead of the entire file
    - Doesn't perform any image decompression
    - Doesn't load the pixel data into memory

    This works for most standard JPEG files (including progressive JPEGs) but may fail
    for some unusual formats or corrupted files. In those cases, an ImageDimensionError
    is raised and a full image decode may be needed as fallback.

    Args:
        file_path: Path or URI to the JPEG file

    Returns:
        Tuple of (width, height)

    Raises:
        ImageDimensionError: If dimensions cannot be extracted from headers
    """
    pass


def get_png_dimensions(file_path: PathLike) -> Tuple[int, int]:
    """Try to efficiently get PNG dimensions from file headers without decoding the image.

    This method reads only the PNG IHDR (Image Header) chunk which is always the first
    chunk after the PNG signature. This is much faster than decoding the entire image as it:
    - Only reads the first ~30 bytes of the file
    - Doesn't perform any image decompression
    - Doesn't load the pixel data into memory

    This works for all valid PNG files since the IHDR chunk is mandatory and must appear
    first according to the PNG specification. However, it may fail for corrupted files
    or files that don't follow the PNG spec. In those cases, an ImageDimensionError is
    raised and a full image decode may be needed as fallback.

    Args:
        file_path: Path or URI to the PNG file

    Returns:
        Tuple of (width, height)

    Raises:
        ImageDimensionError: If dimensions cannot be extracted from headers
    """
    pass


def get_image_dimensions(image_path: PathLike) -> Tuple[int, int]:
    """Get image dimensions using the most efficient method available.

    Args:
        image_path: Path or URI to the image file

    Returns:
        Tuple of (width, height)

    Raises:
        Exception: If image dimensions cannot be extracted using any method
    """
    pass


def get_images_from_folder(folder: PathLike) -> Iterable[Image]:
    """Yields an Image structure for all images in the given folder.

    The order of the images is arbitrary. Images in nested folders are included.

    Args:
        folder: Path or URI to the folder containing images.
    """
    pass
