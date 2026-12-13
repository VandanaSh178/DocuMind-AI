from pypdf import PdfReader
from fastapi import UploadFile, HTTPException
from io import BytesIO


async def extract_text_from_pdf(file: UploadFile):

    # Validate PDF extension
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    # Read uploaded file
    contents = await file.read()

    if not contents:
        raise HTTPException(
            status_code=400,
            detail="Uploaded PDF is empty."
        )

    try:
        pdf = PdfReader(BytesIO(contents))

        if pdf.is_encrypted:
            raise HTTPException(
                status_code=400,
                detail="Encrypted PDFs are not supported."
            )

        pages = []

        for page_number, page in enumerate(pdf.pages, start=1):

            text = page.extract_text() or ""

            if text.strip():

                pages.append({
                    "page": page_number,
                    "text": text.strip()
                })

        if not pages:
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF."
            )

        return {
            "filename": file.filename,
            "total_pages": len(pdf.pages),
            "extracted_pages": pages,
            "total_characters": sum(
                len(page["text"]) for page in pages
            )
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Failed to process PDF: {str(e)}"
        )