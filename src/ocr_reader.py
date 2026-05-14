import io
from pathlib import Path

from PIL import Image
import pytesseract
from pdf2image import convert_from_bytes

import os

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "tif", "tiff", "pdf"}

# Configure Tesseract path for Windows
TESSERACT_CMD = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
if os.path.exists(TESSERACT_CMD):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_CMD

# Configure Poppler path for Windows
POPPLER_PATH = r"C:\Users\ASHUTOSH SAHU\AppData\Local\Microsoft\WinGet\Packages\oschwartz10612.Poppler_Microsoft.Winget.Source_8wekyb3d8bbwe\poppler-25.07.0\Library\bin"


def is_allowed_file(filename: str) -> bool:
    extension = Path(filename).suffix.lower().lstrip('.')
    return extension in ALLOWED_EXTENSIONS


def _image_to_text(image: Image.Image) -> str:
    return pytesseract.image_to_string(image, lang="eng").strip()


def extract_text_from_bytes(file_bytes: bytes, filename: str) -> str:
    extension = Path(filename).suffix.lower().lstrip('.')
    if extension == "pdf":
        kwargs = {}
        if os.path.exists(POPPLER_PATH):
            kwargs["poppler_path"] = POPPLER_PATH
        images = convert_from_bytes(file_bytes, **kwargs)
        text_parts = [_image_to_text(image) for image in images]
        return "\n".join(part for part in text_parts if part)

    image = Image.open(io.BytesIO(file_bytes))
    return _image_to_text(image)
