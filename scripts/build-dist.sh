#!/usr/bin/env bash
#
# Builds the distributable zip for First Sans.
#
#   dist/FirstSans-<version>.zip
#     FirstSans-<version>/
#       FirstSans-Regular.otf
#       LICENSE.txt
#       INSTALL.txt
#
# The zip is byte-for-byte reproducible: file order, timestamps and
# permissions are fixed, so rebuilding from a clean checkout gives the
# same SHA-256. Pass a version to override the contents of VERSION, e.g.
#
#   ./scripts/build-dist.sh 1.010
#
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VERSION="${1:-$(tr -d '[:space:]' < "$ROOT/VERSION")}"
NAME="FirstSans-$VERSION"
FONT="$ROOT/fonts/FirstSans-Regular.otf"

for file in "$FONT" "$ROOT/LICENSE" "$ROOT/docs/INSTALL.txt"; do
  [ -f "$file" ] || { echo "error: missing $file" >&2; exit 1; }
done

STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT

PKG="$STAGE/$NAME"
mkdir -p "$PKG"
cp "$FONT" "$PKG/FirstSans-Regular.otf"
cp "$ROOT/LICENSE" "$PKG/LICENSE.txt"
cp "$ROOT/docs/INSTALL.txt" "$PKG/INSTALL.txt"

# Normalise so the archive does not depend on checkout time or umask.
TZ=UTC find "$PKG" -exec touch -t 198001010000 {} +
chmod 755 "$PKG"
chmod 644 "$PKG"/*

mkdir -p "$ROOT/dist"
rm -f "$ROOT/dist/$NAME.zip"
( cd "$STAGE" && TZ=UTC zip -X -9 -q -r "$ROOT/dist/$NAME.zip" "$NAME" )

echo "built dist/$NAME.zip"
echo
unzip -l "$ROOT/dist/$NAME.zip" | sed 's/^/  /'
echo
if command -v shasum >/dev/null 2>&1; then
  shasum -a 256 "$ROOT/dist/$NAME.zip" | sed 's/^/  /'
else
  sha256sum "$ROOT/dist/$NAME.zip" | sed 's/^/  /'
fi
