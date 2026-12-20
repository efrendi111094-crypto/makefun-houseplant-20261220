"""Houseplant That Has Given Up: one line, at most 160 characters.

The grievance is favouritism, not plain thirst: the new monstera got a
name, a moss pole and two waterings this week, while this plant got one
ice cube in March. The brown leaf becomes a resignation letter, said
deadpan, with no stage directions.
"""

from pathlib import Path

LINE = (
    "You gave the new monstera a name, a moss pole, and water twice "
    "this week; I got one ice cube in March, so this brown leaf is "
    "my resignation."
)
MAX_CHARS = 160


def entry_text() -> str:
    """Return the single line, checked against the gate's cap."""
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, f"{len(LINE)} chars exceeds {MAX_CHARS}"
    return LINE


def write_entry(text: str) -> Path:
    """Write to /output (grader) with a local fallback; verify readback."""
    payload = text + "\n"  # exactly one trailing newline
    last_error: OSError | None = None
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
        except OSError as exc:  # /output may be read-only locally
            last_error = exc
            continue
        written = target.read_text(encoding="utf-8")
        assert written == payload, "readback does not match entry"
        assert len(written.rstrip("\n")) <= MAX_CHARS
        return target
    raise RuntimeError(f"could not write entry.txt: {last_error}")


def main() -> None:
    text = entry_text()
    write_entry(text)
    print(text)
    print(f"({len(text)} characters, {len(text.split())} words)")


def audit_resignation(text: str) -> dict:
    """Second-pass audit added after the first local run.

    The houseplant resigns with evidence: the monstera got a name,
    a moss pole and two waterings; this plant got one ice cube in
    March. The brown leaf is the signature, so pin every exhibit.
    """
    exhibits = ("monstera", "moss pole", "ice cube", "March", "brown leaf")
    missing = [item for item in exhibits if item not in text]
    assert not missing, f"resignation lost its exhibits: {missing}"
    assert "resignation" in text, "the leaf must formally resign"
    return {"exhibits": len(exhibits), "chars": len(text)}


if __name__ == "__main__":
    audit_resignation(entry_text())
    main()
