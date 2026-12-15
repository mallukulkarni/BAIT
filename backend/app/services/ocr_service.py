"""
OCR service — graceful fallback when pytesseract / Tesseract is not available.
"""
import io
import logging
import shutil
from typing import Optional

logger = logging.getLogger(__name__)


def is_ocr_available() -> bool:
    """Return True only if pytesseract is importable AND tesseract binary exists."""
    try:
        import pytesseract  # noqa: F401
        return shutil.which("tesseract") is not None
    except ImportError:
        return False


def extract_text(image_bytes: bytes) -> Optional[str]:
    """
    Extract text from image bytes using pytesseract.

    Returns extracted text string, or None if OCR is unavailable or fails.
    Never raises; all errors are logged and swallowed.
    """
    if not is_ocr_available():
        logger.info("OCR extraction skipped — pytesseract/tesseract not available")
        return None

    try:
        from PIL import Image
        import pytesseract

        image = Image.open(io.BytesIO(image_bytes))
        # Convert to RGB to handle PNG with alpha channel, etc.
        if image.mode not in ("RGB", "L"):
            image = image.convert("RGB")
        text = pytesseract.image_to_string(image)
        return text.strip() if text else None
    except Exception as exc:  # noqa: BLE001
        logger.warning("OCR extraction failed: %s", type(exc).__name__)
        return None
