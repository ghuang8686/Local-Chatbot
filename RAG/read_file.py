## Read the txt file
with open("./data/docs/initiative_queries.txt", "r", encoding="utf-8") as f:
    content = f.read()


## Read the ppt

from pptx import Presentation

prs = Presentation("./data/docs/Data_Training_ByTopic.pptx")

texts = []

for i, slide in enumerate(prs.slides, start=1):
    texts.append(f"--- Slide {i} ---")

    for shape in slide.shapes:
        if hasattr(shape, "text"):
            texts.append(shape.text)

    if slide.notes_slide:
        texts.append("Notes:")
        texts.append(slide.notes_slide.notes_text_frame.text)

full_text = "\n".join(texts)

