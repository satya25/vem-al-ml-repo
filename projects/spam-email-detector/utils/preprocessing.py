"""
===============================================================================
AI ALCHEMYHUB - Spam Email Detector
Module: Text Preprocessing (NLP Cleaning)
===============================================================================

PURPOSE:
This module performs basic text cleaning before ML processing.

WHY THIS MATTERS:
Raw text is noisy. Machine Learning models perform better when text is:
- lowercased
- cleaned of extra spaces and symbols
- normalized into a consistent format

BEGINNER FOCUS:
We intentionally avoid advanced NLP (like stemming/lemmatization)
to keep learning simple and intuitive.
===============================================================================
"""


def clean_text(text: str) -> str:
    """
    Clean raw email text for NLP model.

    Steps:
    ------
    1. Convert to lowercase
    2. Remove newline and carriage return characters
    3. Remove extra spaces
    4. Strip leading/trailing whitespace

    Parameters:
    -----------
    text : str
        Raw input email text

    Returns:
    --------
    str
        Cleaned and normalized text ready for vectorization
    """

    if not isinstance(text, str):
        return ""

    # Normalize to string and lowercase
    text = text.lower()

    # Remove line breaks
    text = text.replace("\n", " ").replace("\r", " ")

    # Remove repeated spaces
    text = " ".join(text.split())

    # Final trim
    text = text.strip()

    return text