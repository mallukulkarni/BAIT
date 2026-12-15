"""
Scam Analyzer endpoints — message, URL, and screenshot analysis.
Never fetches user-submitted URLs. Never stores submitted content.
"""
import hashlib
import io
import logging
from typing import Optional

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.dependencies import get_db, get_optional_user
from app.models.models import AnalysisHistory, User
from app.schemas.analyzer import (
    AnalysisResult,
    MessageAnalysisRequest,
    ScreenshotAnalysisResult,
    URLAnalysisRequest,
)
from app.services import analysis_engine, ocr_service

logger = logging.getLogger(__name__)
router = APIRouter()

ALLOWED_MIME = {"image/jpeg", "image/png", "image/jpg"}
ALLOWED_EXT = {".jpg", ".jpeg", ".png"}
# Magic bytes for image validation
MAGIC_BYTES = {
    b"\xff\xd8\xff": "image/jpeg",
    b"\x89PNG": "image/png",
}


def _check_magic(data: bytes) -> bool:
    for magic in MAGIC_BYTES:
        if data[: len(magic)] == magic:
            return True
    return False


def _record_analysis(
    db: Session,
    user: Optional[User],
    analysis_type: str,
    input_text: str,
    risk_level: str,
    indicators_count: int,
) -> None:
    try:
        input_hash = hashlib.sha256(input_text.encode("utf-8")).hexdigest()
        record = AnalysisHistory(
            user_id=user.id if user else None,
            analysis_type=analysis_type,
            input_hash=input_hash,
            risk_level=risk_level,
            indicators_count=indicators_count,
        )
        db.add(record)
        db.commit()
    except Exception:
        logger.warning("Failed to record analysis history", exc_info=True)
        db.rollback()


@router.post("/message", response_model=AnalysisResult)
def analyze_message(
    payload: MessageAnalysisRequest,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    text = payload.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Message text cannot be empty.")
    if len(text) > 10000:
        raise HTTPException(status_code=400, detail="Message too long (max 10,000 characters).")

    result = analysis_engine.analyze_message(text)
    _record_analysis(db, current_user, "message", text, result["risk_level"], len(result["indicators"]))
    return result


@router.post("/url", response_model=AnalysisResult)
def analyze_url(
    payload: URLAnalysisRequest,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    url = payload.url.strip()
    if not url:
        raise HTTPException(status_code=400, detail="URL cannot be empty.")
    if len(url) > 2000:
        raise HTTPException(status_code=400, detail="URL too long.")

    result = analysis_engine.analyze_url(url)
    _record_analysis(db, current_user, "url", url, result["risk_level"], len(result["indicators"]))
    return result


@router.post("/screenshot", response_model=ScreenshotAnalysisResult)
async def analyze_screenshot(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    # Validate extension
    import os
    ext = os.path.splitext(file.filename or "")[1].lower()
    if ext not in ALLOWED_EXT:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type. Allowed: {', '.join(ALLOWED_EXT)}",
        )

    # Read and check size
    max_bytes = settings.MAX_UPLOAD_SIZE_MB * 1024 * 1024
    data = await file.read(max_bytes + 1)
    if len(data) > max_bytes:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Maximum size is {settings.MAX_UPLOAD_SIZE_MB} MB.",
        )

    # Validate magic bytes
    if not _check_magic(data):
        raise HTTPException(status_code=400, detail="File does not appear to be a valid image.")

    # Validate with Pillow
    try:
        from PIL import Image
        img = Image.open(io.BytesIO(data))
        img.verify()
    except Exception:
        raise HTTPException(status_code=400, detail="Could not process image. Please upload a valid PNG or JPEG.")

    # OCR
    ocr_available = ocr_service.is_ocr_available()
    extracted_text: Optional[str] = None

    if ocr_available:
        extracted_text = ocr_service.extract_text(data)

    # Analyze extracted text if available, else return minimal result
    if extracted_text:
        msg_result = analysis_engine.analyze_message(extracted_text)
        _record_analysis(db, current_user, "screenshot", extracted_text, msg_result["risk_level"], len(msg_result["indicators"]))
        return ScreenshotAnalysisResult(
            **msg_result,
            ocr_available=True,
            extracted_text=extracted_text,
        )
    else:
        _record_analysis(db, current_user, "screenshot", file.filename or "image", "unknown", 0)
        return ScreenshotAnalysisResult(
            risk_level="unknown",
            score=0,
            indicators=[],
            reasons=[],
            recommended_actions=[
                "OCR text extraction was not available or failed.",
                "Please copy the message text and use the Message Analysis tab instead.",
            ],
            disclaimer=analysis_engine.DISCLAIMER,
            ocr_available=ocr_available,
            extracted_text=None,
        )
