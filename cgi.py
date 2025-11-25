"""
Minimal subset of the deprecated stdlib `cgi` module required by httpx 0.13.
"""

from __future__ import annotations

from typing import Dict, Tuple


def parse_header(line: str) -> Tuple[str, Dict[str, str]]:
    if line is None:
        return "", {}
    parts = [part.strip() for part in line.split(";")]
    main_value = parts[0] if parts else ""
    params: Dict[str, str] = {}
    for item in parts[1:]:
        if "=" in item:
            key, value = item.split("=", 1)
            params[key.strip().lower()] = value.strip().strip('"')
    return main_value, params

