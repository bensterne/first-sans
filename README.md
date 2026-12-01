# First Sans

A free, open-source revival of **Caslon Egyptian** (1816), the first commercially
available sans serif typeface, cut by William Caslon IV. First Sans stays close to
the original letterforms, with opinionated updates to letters like **G**, **K**,
**V** and **Z**, and to the punctuation.

- [**Download the latest release**](https://github.com/bensterne/first-sans/releases/latest)
- [Specimen and the story behind it](https://firstsans.bensterne.com/)
- [SIL Open Font License 1.1](LICENSE) — free for personal and commercial use

## Download

| What | Link |
| --- | --- |
| Font + license, ready to distribute | [FirstSans-1.009.zip](https://github.com/bensterne/first-sans/releases/latest/download/FirstSans-1.009.zip) |
| Zip that always points at the newest release | [FirstSans.zip](https://github.com/bensterne/first-sans/releases/latest/download/FirstSans.zip) |
| The font file on its own | [FirstSans-Regular.otf](fonts/FirstSans-Regular.otf) |

For scripts or package managers, the font is also available straight from the
repository without a release:

```
https://raw.githubusercontent.com/bensterne/first-sans/main/fonts/FirstSans-Regular.otf
```

## About the font

First Sans is a single regular weight, 117 glyphs: the Latin alphabet in upper and
lower case, figures, punctuation, and Western European accented characters.

Two alternates are included, an alternate **G** and an alternate **T**. They are
exposed through the OpenType `aalt` feature, so you will find them in your design
application's glyph panel (Illustrator, InDesign, Figma) rather than in the
OpenType features menu.

The font is built from original artwork in Adobe Illustrator, compiled with
Fontself Maker. Version 1.009 is the first open-source release.

## Installing

**macOS** — double-click `FirstSans-Regular.otf` and choose *Install Font*.

**Windows** — right-click the file and choose *Install* (or *Install for all users*).

**Linux** — copy it to `~/.local/share/fonts/` and run `fc-cache -f -v`.

The download zip also contains these instructions as `INSTALL.txt`.

## License

First Sans is licensed under the [SIL Open Font License, Version 1.1](LICENSE).

In practice that means you can use it for anything, including commercial work,
bundle it with software, modify it, and redistribute it. Two conditions apply:

1. The font files may not be **sold on their own**.
2. Modified versions must also be released under the OFL and **must not use the
   reserved name "First Sans"**. If you change the font, please rename it.

Documents, images and products made with the font belong to you and are not
covered by the license.

## Contributing

Bug reports, glyph corrections, kerning fixes and additions are welcome. Because
the typeface is drawn in Illustrator and compiled with Fontself, there is no
`.glyphs` or `.ufo` source in this repository yet; open an issue with the details
and, if you can, a corrected OTF that follows the naming rules below.

If you publish a derivative, give it a name of its own and keep the original
copyright notice and the full OFL text with the files. That is all the license
asks in return.

## Repository layout

```
fonts/FirstSans-Regular.otf      the shipped font, with license metadata embedded
docs/INSTALL.txt                 install notes, copied into every release zip
scripts/build-dist.sh            builds dist/FirstSans-<version>.zip
scripts/update-font-metadata.py  writes copyright/license/URLs into the binary
VERSION                          current version, drives the zip name and tag
LICENSE                          SIL Open Font License 1.1
FONTLOG.txt                      version history
```

### Building the release zip

```sh
./scripts/build-dist.sh            # uses VERSION
./scripts/build-dist.sh 1.010      # or a version you pass in
```

The output is `dist/FirstSans-<version>.zip` containing the OTF, `LICENSE.txt`
and `INSTALL.txt`. Timestamps and permissions are normalised, so repeated builds
from the same checkout are stable; the exact bytes can differ slightly between
`zip` implementations, so compare against the `checksums.txt` published with
each release.

### Releasing

1. Bump `VERSION` and add an entry to `FONTLOG.txt`.
2. Commit, then tag and push:

   ```sh
   git tag v1.010 && git push origin v1.010
   ```

The [release workflow](.github/workflows/release.yml) builds the zip, checks that
the tag matches `VERSION`, and attaches it to a new GitHub release.

### Updating the font metadata

```sh
python3 -m venv .venv && .venv/bin/pip install fonttools
.venv/bin/python scripts/update-font-metadata.py
```

This sets the copyright, license, designer and URL fields, and the `OS/2` vendor
ID, without touching outlines, metrics or layout tables.

## Credits

Designed by [Ben Sterne](https://bensterne.com/).

Based on *Two Lines English Egyptian* (Caslon Egyptian, 1816) by William Caslon IV,
which is in the public domain.

---

Copyright (c) 2024-2026 Ben Sterne, with Reserved Font Name "First Sans".
