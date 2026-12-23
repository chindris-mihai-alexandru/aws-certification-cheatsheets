"""Podcast transcript (app artifact markdown) -> collapsible HTML block."""
import html
import re

_SPEAKER = re.compile(r"\*\*([^*]+):\*\*\s*(.*)")


def transcript_html(md: str) -> str:
    """One paragraph per turn; the title and cast line are not dialogue."""
    turns: list[tuple[str, list[str]]] = []
    for raw in md.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        match = _SPEAKER.match(line)
        if match:
            text = re.sub(r"\*\*([^*]+)\*\*", r"\1", match.group(2))
            turns.append((match.group(1).strip(), [text]))
        elif turns:
            turns[-1][1].append(re.sub(r"\*\*([^*]+)\*\*", r"\1", line))
    paras = "".join(
        f'<p><strong>{html.escape(speaker)}:</strong> {html.escape(" ".join(parts).strip())}</p>'
        for speaker, parts in turns
        if " ".join(parts).strip()
    )
    return f'<details class="transcript"><summary>Transcript</summary>{paras}</details>'
