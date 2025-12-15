def chunk_sql_file(filepath):
    """Split by custom SQL query marker"""
    with open(filepath, 'r') as f:
        text = f.read()
    
    # Split by the marker
    queries = text.split("-- START QUERY")
    
    chunks = []
    for query in queries:
        if query.strip():
            chunks.append("-- START QUERY" + query)  # Keep marker
    
    return chunks

from pptx import Presentation

def chunk_pptx_by_slide(filepath):
    """Extract text from each slide as a separate chunk"""
    prs = Presentation(filepath)
    
    chunks = []
    for i, slide in enumerate(prs.slides):
        slide_text = f"### Slide {i+1}\n"
        
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                slide_text += shape.text + "\n"
        
        if slide_text.strip():
            chunks.append(slide_text)
    
    return chunks


def chunk_pptx_by_slide(filepath, max_tokens=300, min_tokens=50):
    """Extract slides, but split large ones, merge tiny ones"""
    prs = Presentation(filepath)
    
    chunks = []
    current_slide_text = ""
    
    for i, slide in enumerate(prs.slides):
        slide_text = f"### Slide {i+1}\n"
        
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                slide_text += shape.text + "\n"
        
        word_count = len(slide_text.split())
        token_est = word_count * 1.3
        
        # If slide is huge, split it internally
        if token_est > max_tokens:
            sentences = nltk.sent_tokenize(slide_text)
            for sentence in sentences:
                current_slide_text += sentence + " "
                if len(current_slide_text.split()) * 1.3 > max_tokens:
                    chunks.append(current_slide_text.strip())
                    current_slide_text = ""
        # If slide is tiny, accumulate with next
        elif token_est < min_tokens:
            current_slide_text += slide_text + "\n"
        else:
            if current_slide_text:
                chunks.append(current_slide_text.strip())
            chunks.append(slide_text)
            current_slide_text = ""
    
    if current_slide_text:
        chunks.append(current_slide_text)
    
    return chunks