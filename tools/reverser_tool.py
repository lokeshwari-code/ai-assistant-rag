from langchain.tools import tool

@tool
def reverse_text(text: str) -> str:
    """
    Reverse a given string.
    """

    return text[::-1]