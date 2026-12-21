"""AI Stocks or Bitcoin — one line, one year out.

Writes the single-line forecast to ``entry.txt`` in the output directory
(``MAKEFUN_OUTPUT_DIR`` environment override, default ``/output``).

The call, in one mechanism: reported AI earnings aggregate profit that
its own parts contradict — ~3-year-life GPUs depreciated over ~6 years.
When the refresh bill lands before the revenue, Bitcoin, which has no
depreciation schedule, wins the relative trade. Anchored and falsifiable:
65% probability, 15+ points, settled by Dec 2027.
"""

import os
from pathlib import Path

ENTRY = (
    "65% Bitcoin beats AI stocks by 15+ points by Dec 2027: AI flatters "
    "earnings by booking 3-year GPUs over 6 years, so the refresh bill "
    "lands before the revenue does."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry must be 1-180 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
