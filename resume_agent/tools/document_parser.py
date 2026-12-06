from pathlib import Path
from typing import cast

import fitz  # type: ignore[reportMissingTypeStubs]
from docx import Document

BASE_DIR = Path(__file__).resolve().parents[2]
INPUT_DIR = (BASE_DIR / "inputs").resolve()

def extract_document_text(filename: str) -> dict[str, str]:
    """Extract text from a resume or job description."""

    path = (INPUT_DIR / filename).resolve()

    if not path.is_relative_to(INPUT_DIR):
        return {"error": "Invalid file path"}

    if not path.is_file():
        return {"error": "File not found"}

    if path.stat().st_size > 10 * 1024 * 1024:
        return {"error": "File exceeds 10 MB limit"}

    extension = path.suffix.lower()

    try:
        if extension == ".pdf":
            with fitz.open(path) as pdf:
                pdf_text: list[str] = []
                for page in pdf:
                    page_text = cast(str, page.get_text("text"))  # type: ignore[reportUnknownMemberType]
                    pdf_text.append(page_text)
                text = "\n".join(pdf_text)

        elif extension == ".docx":
            doc = Document(str(path))
            text = "\n".join(
                paragraph.text for paragraph in doc.paragraphs
            )

        elif extension == ".txt":
            text = path.read_text(encoding="utf-8")

        else:
            return {"error": "Unsupported file format"}

        if not text.strip():
            return {"error": "No readable text found"}

        return {
            "filename": filename,
            "content": text
        }

    except Exception as exc:
        return {"error": f"Document extraction failed: {exc}"}