import re


def clean_text(text):

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    # Remove leading/trailing spaces
    text = text.strip()

    return text


if __name__ == "__main__":

    sample = """
        Hello      World

        Welcome     to      RAG
    """

    print(clean_text(sample))