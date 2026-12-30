"""Load SOP documents from ``data/sops``.

TODO(sprint-2, 2.3): upload to S3 and sync a Bedrock Knowledge Base instead.
"""

from dataclasses import dataclass
from pathlib import Path

from sdc.config import get_settings


@dataclass(frozen=True)
class SopChunk:
    document: str
    section: str
    text: str


def load_sops(sop_dir: Path | None = None) -> list[SopChunk]:
    sop_dir = sop_dir or get_settings().data_dir / "sops"
    chunks: list[SopChunk] = []
    for path in sorted(sop_dir.glob("*.md")):
        section, buf = "intro", list[str]()
        for line in path.read_text().splitlines():
            if line.startswith("#"):
                if buf:
                    chunks.append(SopChunk(path.name, section, "\n".join(buf).strip()))
                section, buf = line.lstrip("# ").strip(), []
            else:
                buf.append(line)
        if buf:
            chunks.append(SopChunk(path.name, section, "\n".join(buf).strip()))
    return [c for c in chunks if c.text]
