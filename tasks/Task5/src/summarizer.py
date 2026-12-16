
from transformers import pipeline
import re

MODEL_NAME = "sshleifer/distilbart-cnn-12-6"

print("Loading summarization model...")

summarizer = pipeline(
    "summarization",
    model=MODEL_NAME,
    device=-1
)

print("Summarization model loaded successfully!")


def clean_text(text):

    text = re.sub(r'_{2,}', ' ', text)
    text = re.sub(r'[|~]{2,}', ' ', text)
    text = re.sub(r'\s+', ' ', text)

    return text.strip()


def summarize_text(text):

    text = clean_text(text)

    if not text:
        return "No information available"

    try:
        words = text.split()

        # Divide long text into smaller chunks
        chunk_size = 100

        chunks = [
            " ".join(words[i:i + chunk_size])
            for i in range(0, len(words), chunk_size)
        ]

        summaries = []

        for chunk in chunks:

            chunk = chunk.strip()

            if not chunk:
                continue

            # Short text: preserve it rather than producing an empty summary
            if len(chunk.split()) < 10:
                summaries.append(chunk)
                continue

            # Adjust output length to input length
            input_tokens = len(
                summarizer.tokenizer.encode(
                    chunk,
                    truncation=True,
                    max_length=1024
                )
            )

            max_len = min(35, max(12, int(input_tokens * 0.65)))
            min_len = min(8, max(5, max_len // 2))

            result = summarizer(
                chunk,
                max_length=max_len,
                min_length=min_len,
                num_beams=4,
                do_sample=False,
                no_repeat_ngram_size=3,
                truncation=True
            )

            summary = clean_text(
                result[0]["summary_text"]
            )

            if summary:
                summaries.append(summary)

        if summaries:
            return "\n".join(
                f"• {item}" for item in summaries
            )

        return text

    except Exception as error:

        print("Summarization warning:", error)

        return text
