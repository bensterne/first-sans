#!/usr/bin/env python3
"""
Writes the release metadata into the First Sans binary.

Only the `name` table (and the CFF notice) is touched; outlines, metrics,
layout tables and glyph order are left exactly as they are.

Usage:  .venv/bin/python scripts/update-font-metadata.py [path/to/font.otf]
"""

from __future__ import annotations

import sys
from pathlib import Path

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "fonts" / "FirstSans-Regular.otf"

COPYRIGHT = 'Copyright (c) 2024-2026 Ben Sterne, with Reserved Font Name "First Sans".'
DESIGNER = "Ben Sterne"
MANUFACTURER = "Ben Sterne"
VENDOR_URL = "https://firstsans.bensterne.com/"
DESIGNER_URL = "https://bensterne.com/"
LICENSE_URL = "https://openfontlicense.org"
VENDOR_ID = "BNST"  # OS/2 achVendID, was Fontself's placeholder "XXXX"

LICENSE_NOTICE = (
    "This Font Software is licensed under the SIL Open Font License, "
    "Version 1.1.\nThis license is copied below, and is also available "
    f"with a FAQ at:\n{LICENSE_URL}"
)

# The full license travels inside the binary as well as in LICENSE.
_license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
_offset = _license_text.index("-----------------------------------------------------------")
LICENSE_DESCRIPTION = f"{LICENSE_NOTICE}\n\n{_license_text[_offset:].strip()}\n"

# name IDs we manage, in the order they appear in the table
NAMES = {
    0: COPYRIGHT,               # Copyright
    8: MANUFACTURER,            # Manufacturer
    9: DESIGNER,                # Designer
    11: VENDOR_URL,             # Vendor URL
    12: DESIGNER_URL,           # Designer URL
    13: LICENSE_DESCRIPTION,    # License description
    14: LICENSE_URL,            # License information URL
}

PLATFORMS = ((1, 0, 0), (3, 1, 0x409))


def main() -> None:
    font = TTFont(FONT, recalcTimestamp=True)
    name = font["name"]

    for name_id, value in NAMES.items():
        for platform_id, encoding_id, language_id in PLATFORMS:
            name.setName(value, name_id, platform_id, encoding_id, language_id)

    font["OS/2"].achVendID = VENDOR_ID

    # Keep the CFF-level notice in sync with the name table.
    cff = font["CFF "].cff
    top_dict = cff[cff.fontNames[0]].rawDict
    top_dict["Notice"] = LICENSE_NOTICE
    top_dict["Copyright"] = COPYRIGHT

    font.save(FONT)
    print(f"updated {FONT.relative_to(ROOT)} ({len(NAMES)} name records x {len(PLATFORMS)} platforms)")


if __name__ == "__main__":
    main()
