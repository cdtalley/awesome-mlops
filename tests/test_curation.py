"""The portfolio notes are separate from the upstream list."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_readme_names_the_upstream():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "kelvins/awesome-mlops" in text
    assert "Drake Talley did not write the upstream list" in text


def test_notes_do_not_rank_the_catalog():
    notes = (ROOT / "DRAKE_TALLEY_CURATION.md").read_text(encoding="utf-8")
    assert "not a ranking" in notes
    assert "pit-feature-store" in notes
