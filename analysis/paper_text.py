"""The text of the paper for the checks: the main manuscript and, if it exists, the supplementary material.

The supplement (paper/supplement.tex) is a second LaTeX document that is submitted with the manuscript. Generated sections, headline claims and table cells
may live in either file, so those checks read both; the structure of each file is checked on its own.
"""

from __future__ import annotations

from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def main_text(repo: Path = REPO) -> str:
    return (repo / "paper" / "main.tex").read_text()


def supplement_text(repo: Path = REPO) -> str:
    path = repo / "paper" / "supplement.tex"
    return path.read_text() if path.exists() else ""


def paper_text(repo: Path = REPO) -> str:
    """Main manuscript followed by the supplement."""
    return main_text(repo) + "\n" + supplement_text(repo)
