from langchain_core.tools import tool

@tool
def count_rows(input_string: str) -> int:
    """Counts the number of rows in a given string, where each row is separated by a newline character."""
    return len(input_string.split('\n'))
