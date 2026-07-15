from datetime import datetime
from typing import Optional
from urllib.parse import urlparse


def format_date(date_str: str, fmt: str = "%B %Y") -> str:
    if not date_str:
        return ""
    try:
        dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
        return dt.strftime(fmt)
    except (ValueError, TypeError):
        return date_str


def format_number(num: int, decimals: int = 0) -> str:
    return f"{num:,}" if decimals == 0 else f"{num:,.{decimals}f}"


def truncate_text(text: str, max_length: int = 80, suffix: str = "...") -> str:
    if not text or len(text) <= max_length:
        return text
    return text[:max_length] + suffix


def parse_url(url: str) -> Optional[str]:
    parsed = urlparse(url)
    if parsed.scheme and parsed.netloc:
        return url
    return None


def is_valid_url(url: str) -> bool:
    return parse_url(url) is not None