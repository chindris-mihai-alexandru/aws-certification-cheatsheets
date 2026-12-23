"""Inline markdown (**bold**, *italic*) from artifact prose -> HTML."""
import html
import re

_BOLD = re.compile(r"\*\*([^*]+)\*\*")
_ITALIC = re.compile(r"(?<!\*)\*([^*\n]+)\*(?!\*)")


def inline_html(text: str) -> str:
    """Escape HTML-specials (matching the builders' esc), then render emphasis."""
    out = html.escape(text, quote=False)
    out = _BOLD.sub(r"<strong>\1</strong>", out)
    return _ITALIC.sub(r"<em>\1</em>", out)
