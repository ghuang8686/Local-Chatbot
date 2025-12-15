from pathlib import Path
from pptx import Presentation

def load_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")

def load_pptx(path: Path) -> list:
    """
    Load PPTX and return as list of slides, where each slide is a list of content items
    
    Returns:
        [
            ["--- Slide 1 ---", "Title text", "Body text", "Notes: ..."],
            ["--- Slide 2 ---", "Title text", "Body text"],
            ...
        ]
    """
    prs = Presentation(path)
    slides = []

    for i, slide in enumerate(prs.slides, start=1):
        slide_content = [f"--- Slide {i} ---"]

        # Extract text from all shapes
        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                slide_content.append(shape.text.strip())

        # Extract notes if present
        if slide.notes_slide and slide.notes_slide.notes_text_frame:
            notes_text = slide.notes_slide.notes_text_frame.text.strip()
            if notes_text:
                slide_content.append("Notes:")
                slide_content.append(notes_text)

        # Only add slide if it has content
        if len(slide_content) > 1:  # More than just the slide header
            slides.append(slide_content)

    return slides

def load_documents(folder: str):
    docs = []

    for path in Path(folder).iterdir():
        if path.suffix.lower() == ".txt":
            content = load_txt(path)
            doc_type = "txt"

        elif path.suffix.lower() == ".pptx":
            content = load_pptx(path)
            doc_type = "pptx"

        else:
            continue

        docs.append({
            "source": path.name,
            "type": doc_type,
            "content": content
        })

    return docs
