
import re

def clean_text(text):
    text = re.sub(r'_{2,}', ' ', text)
    text = re.sub(r'[|~]{2,}', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def summarize_text(text):
    text = clean_text(text)

    if not text:
        return "No information available"

    # Split text into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)

    if len(sentences) <= 3:
        return "\n".join(f"• {s}" for s in sentences)

    # Select sentences at regular intervals
    selected = sentences[:3]

    if len(sentences) > 6:
        selected.append(sentences[len(sentences) // 2])

    if len(sentences) > 10:
        selected.append(sentences[-1])

    return "\n".join(f"• {s}" for s in selected)
