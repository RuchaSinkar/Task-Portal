
import re
from src.summarizer import summarize_text


def identify_category(text):

    text = text.lower()

    categories = {
        "Financial Information": [
            "revenue", "net profit", "net loss",
            "profit after tax", "turnover", "income",
            "expenditure", "dividend", "balance sheet",
            "assets", "liabilities", "depreciation"
        ],

        "Business Operations": [
            "nature of business", "manufacturing",
            "production", "business activities",
            "products", "services", "distribution"
        ],

        "Company Information": [
            "registered office", "incorporation",
            "company profile", "board of directors",
            "management team", "share capital"
        ],

        "Future Plans": [
            "future plans", "expansion plans",
            "strategic objectives", "plans to expand",
            "business strategy"
        ],

        "Achievements": [
            "milestones", "achievements", "awards",
            "recognition", "significant growth"
        ],

        "Risks and Challenges": [
            "risk management", "business risks",
            "risk factors", "potential threats",
            "uncertainties"
        ],

        "Legal and Compliance": [
            "companies act", "statutory audit",
            "auditor report", "secretarial audit",
            "regulatory requirements", "compliance",
            "section 188", "section 143"
        ],

        "Meetings and Governance": [
            "board meeting", "annual general meeting",
            "independent directors", "committee meeting",
            "director appointment"
        ]
    }

    scores = {}

    for category, keywords in categories.items():

        score = sum(
            2 if " " in keyword else 1
            for keyword in keywords
            if keyword in text
        )

        scores[category] = score

    best_category = max(scores, key=scores.get)

    if scores[best_category] == 0:
        return "General Information"

    return best_category


def extract_entities(text):

    # Remove blank placeholders before extraction
    text = re.sub(r'_{2,}', ' ', text)

    entities = {}

    entities["Amounts"] = re.findall(
        r'(?:₹|Rs\.?|INR|\$|USD|€|£)\s*'
        r'([0-9][0-9,]*(?:\.\d{1,2})?)',
        text,
        re.IGNORECASE
    )

    entities["Percentages"] = re.findall(
        r'\b\d+(?:\.\d+)?%',
        text
    )

    entities["Dates"] = re.findall(
        r'\b\d{1,2}[-/]\d{1,2}[-/]\d{2,4}\b',
        text
    )

    entities["Years"] = re.findall(
        r'\b(?:19|20)\d{2}\b',
        text
    )

    entities["Emails"] = re.findall(
        r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',
        text
    )

    entities["URLs"] = re.findall(
        r'https?://[^\s]+|www\.[^\s]+',
        text
    )

    return entities


def extract_data(pages):

    records = []

    for page in pages:

        lines = [
            line.strip()
            for line in page["text"].split("\n")
            if line.strip()
        ]

        # Remove formatting artefacts
        cleaned_lines = []

        for line in lines:

            line = re.sub(r'_{2,}', ' ', line)
            line = re.sub(r'[|~]{2,}', ' ', line)
            line = re.sub(r'\s+', ' ', line).strip()

            if line:
                cleaned_lines.append(line)

        # Combine page text into manageable chunks
        page_text = " ".join(cleaned_lines)
        words = page_text.split()

        chunk_size = 150

        chunks = [
            " ".join(words[i:i + chunk_size])
            for i in range(0, len(words), chunk_size)
        ]

        for chunk in chunks:

            if not chunk.strip():
                continue

            category = identify_category(chunk)

            summary = summarize_text(chunk)

            entities = extract_entities(chunk)

            records.append({
                "Page Number": page["page"],
                "Category": category,
                "Summary": summary,
                **{
                    key: ", ".join(value)
                    for key, value in entities.items()
                }
            })

    return records
