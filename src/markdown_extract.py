import re


def extract_markdown_images(text):
    """
    Returns list of tuples: (alt_text, url)
    Matches: ![alt](url)
    """
    pattern = r"!\[([^\]]+)\]\(([^)]+)\)"
    matches = re.findall(pattern, text)
    return matches


def extract_markdown_links(text):
    """
    Returns list of tuples: (anchor_text, url)
    Matches: [text](url)
    BUT should NOT match images.
    """
    pattern = r"(?<!\!)\[([^\]]+)\]\(([^)]+)\)"
    matches = re.findall(pattern, text)
    return matches

