import os
from pathlib import Path


LINE = "My agent turned the meeting into an email, then the email into a meeting, and billed me for both."


def main():
    """Write the deterministic entry to the configured output directory."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise SystemExit(f"Could not create output directory {output_dir}: {exc}") from exc
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
