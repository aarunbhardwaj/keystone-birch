"""Misc helper not described in any spec."""


def slugify(text: str) -> str:
    return "-".join(text.lower().split())
