#!/usr/bin/env bash

set -euo pipefail

# Locate the website and Overleaf repositories.
WEBSITE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OVERLEAF_ROOT="$HOME/Documents/Overleaf/CV"

# Retrieve the latest CV files from Overleaf.
echo "Retrieving latest bibliography from Overleaf..."

git -C "$OVERLEAF_ROOT" pull --ff-only

# Generate the website publication data.
echo ""
echo "Updating website publications..."

"$WEBSITE_ROOT/.venv/bin/python" \
    "$WEBSITE_ROOT/scripts/build_publications.py"

# Report changes.
echo ""
echo "Publication update complete."
echo ""

git -C "$WEBSITE_ROOT" status --short

echo ""
echo "Review changes before committing and pushing."