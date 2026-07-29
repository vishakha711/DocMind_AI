import re
def clean_text(text: str) -> str:
    # Remove leading and trailing spaces
    text = text.strip()

    # Replace multiple spaces with a single space
    text = re.sub(r"[ ]+", " ", text)

    # Replace multiple new lines with a single new line
    text = re.sub(r"\n+", "\n", text)

    # Replace multiple tabs with a single space
    text = re.sub(r"\t+", " ", text)

    # Remove unwanted special characters (optional)
    # Uncomment if needed
    # text = re.sub(r"[^\w\s.,!?():;/%-]", "", text)

    return text