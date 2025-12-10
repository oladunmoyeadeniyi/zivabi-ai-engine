from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel
from typing import Optional

# ---------------------------------------------------------------------------
# Ziva BI - AI Engine (Python side)
# ---------------------------------------------------------------------------
# This is the entry point for the Python-based AI/OCR service.
#
# In the long term, this service will:
# - Receive documents (or references to documents) from the NestJS backend.
# - Run OCR, GL/dimension prediction, duplicate detection, fraud checks, etc.
# - Return structured JSON results back to NestJS.
#
# For now, we expose a tiny, well-typed API surface with stub behaviour so
# that integration can be built and tested safely.
# ---------------------------------------------------------------------------

app = FastAPI(
    title="Ziva BI - AI Engine",
    version="0.1.0",
    description="Python-based AI/OCR microservice for Ziva BI."
)


class ExpenseReceiptAnalysisRequest(BaseModel):
    """Request body for analyzing an expense receipt by reference.

    In production, NestJS will typically send:
    - tenant_id: which tenant the document belongs to.
    - document_id: ID in the documents table on the core backend.

    The AI service can then use this to fetch the file from object storage.
    """

    tenant_id: str
    document_id: str
    # Later: extra context fields like employee_id, gl_hints, etc.


class ExpenseReceiptAnalysisResponse(BaseModel):
    """Response structure returned after analyzing a receipt.

    Fields mirror what the NestJS AiService expects and will later
    be expanded to include GL/dimension suggestions and more.
    """

    ocr_confidence: int
    duplicate_suspected: bool
    # Placeholders for future expansion:
    # suggested_gl_code: Optional[str] = None
    # suggested_pl_group: Optional[str] = None


@app.get("/health", include_in_schema=False)
async def health() -> dict:
    """Simple health endpoint so Render and other tools can check liveness."""

    return {"status": "ok", "service": "zivabi-ai-engine", "version": "0.1.0"}


@app.post("/ai/expense/receipt/analyze", response_model=ExpenseReceiptAnalysisResponse)
async def analyze_expense_receipt(payload: ExpenseReceiptAnalysisRequest) -> ExpenseReceiptAnalysisResponse:
    """Stub endpoint for analyzing an expense receipt.

    In the future, this function will:
    - Locate the file for (tenant_id, document_id) in object storage.
    - Run OCR (e.g., via Tesseract or cloud OCR APIs).
    - Run ML models for GL/dimension prediction and duplicate detection.
    - Return rich structured information for the core backend.

    For now, it returns fixed values that match the current NestJS AiService
    stub so that we can replace the stub with a real HTTP client later.
    """

    # Stub behaviour: always medium confidence and no duplicate.
    return ExpenseReceiptAnalysisResponse(
        ocr_confidence=75,
        duplicate_suspected=False,
    )
