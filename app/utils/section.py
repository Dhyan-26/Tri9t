import re


def extract_section_number(heading: str) -> str | None:
    """
    Extract section number from a heading.

    Examples:
        "2.1 Battery Life" -> "2.1"
        "4 Alarm" -> "4"
        "2.1.1.1 Battery" -> "2.1.1.1"
    """

    match = re.match(r"^(\d+(?:\.\d+)*)", heading)

    if match:
        return match.group(1)

    return None