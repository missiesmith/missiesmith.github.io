"""
Convert the private Overleaf CV bibliography into
public-facing publication data for the Jekyll website.

The original bibliography is never modified or copied
into the website repository.
"""

import json
import re
from pathlib import Path

import bibtexparser
from bibtexparser.bparser import BibTexParser
from pylatexenc.latex2text import LatexNodes2Text


# --------------------------------------------------
# File locations
# --------------------------------------------------

WEBSITE_ROOT = Path(__file__).resolve().parents[1]

BIB_FILE = (
    Path.home()
    / "Documents"
    / "Overleaf"
    / "CV"
    / "publications.bib"
)

OUTPUT_FILE = WEBSITE_ROOT / "_data" / "publications.json"


# --------------------------------------------------
# Publication categories
# --------------------------------------------------

CATEGORIES = {
    "article": "Refereed Journal Articles",
    "inproceedings": "Refereed Conference Proceedings",
    "inbook": "Book Chapters",
    "misc": "Abstracts, Workshops, Posters, and Panels",
    "patent": "Patents and Patent Applications",
}

RECENT_TYPES = {
    "article",
    "inproceedings",
    "inbook",
}

# Add citation keys here to exclude specific records
# from the public website.

EXCLUDED_KEYS = set()


# --------------------------------------------------
# Text processing
# --------------------------------------------------

def clean_text(value):
    """Convert LaTeX text to readable plain text."""

    if not value:
        return ""

    text = LatexNodes2Text().latex_to_text(value)

    text = text.replace("--", "–")

    return " ".join(text.split())


def parse_authors(value):
    """Convert BibTeX authors into structured records."""

    authors = []

    for raw_name in re.split(r"\s+and\s+", value):

        graduate_advisee = bool(
            re.search(
                r"\\textsuperscript\s*\{\s*\\S\s*\}",
                raw_name,
            )
        )

        mentee = bool(
            re.search(
                r"\\textsuperscript\s*\{\s*\\ddag\s*\}",
                raw_name,
            )
        )

        raw_name = re.sub(
            r"\\textsuperscript\s*\{[^{}]*\}",
            "",
            raw_name,
        )

        equal_first_author = "*" in raw_name

        name = clean_text(raw_name.replace("*", ""))

        # Convert Last, First to First Last.

        if "," in name:
            parts = [p.strip() for p in name.split(",")]

            if len(parts) == 2:
                name = f"{parts[1]} {parts[0]}"

            elif len(parts) == 3:
                name = f"{parts[2]} {parts[0]} {parts[1]}"

        authors.append({
            "name": name,
            "is_me": name.casefold() == "missie smith",
            "equal_first_author": equal_first_author,
            "graduate_advisee": graduate_advisee,
            "mentee": mentee,
        })

    return authors


def parse_month(value):
    """Convert a publication month to a sortable number."""

    months = {
        "jan": 1, "feb": 2, "mar": 3,
        "apr": 4, "may": 5, "jun": 6,
        "jul": 7, "aug": 8, "sep": 9,
        "oct": 10, "nov": 11, "dec": 12,
    }

    value = clean_text(value).lower()

    if value.isdigit():
        number = int(value)
        return number if 1 <= number <= 12 else 0

    return months.get(value[:3], 0)


def doi_link(value):
    """Generate a standardized DOI link."""

    value = clean_text(value)

    if not value:
        return ""

    value = re.sub(
        r"^(https?://(dx\.)?doi\.org/|doi:\s*)",
        "",
        value,
        flags=re.IGNORECASE,
    )

    if not re.fullmatch(r"10\.\d{4,9}/\S+", value):
        return ""

    return f"https://doi.org/{value}"


# --------------------------------------------------
# Convert an individual publication
# --------------------------------------------------

def convert_entry(entry):

    entry_type = entry["ENTRYTYPE"]
    key = entry["ID"]

    if entry_type not in CATEGORIES:
        raise ValueError(
            f"Unsupported publication type: {entry_type} ({key})"
        )

    year = clean_text(entry.get("year", ""))

    if not re.fullmatch(r"\d{4}", year):
        raise ValueError(
            f"Missing or invalid publication year: {key}"
        )

    title = clean_text(entry.get("title", ""))

    if not title or not entry.get("author"):
        raise ValueError(
            f"Missing title or authors: {key}"
        )

    venue = (
        entry.get("journal")
        or entry.get("booktitle")
        or entry.get("howpublished")
        or ""
    )

    return {
        "key": key,
        "type": entry_type,
        "category": CATEGORIES[entry_type],
        "title": title,
        "authors": parse_authors(entry["author"]),
        "venue": clean_text(venue),
        "year": int(year),
        "month": parse_month(entry.get("month", "")),
        "volume": clean_text(entry.get("volume", "")),
        "number": clean_text(entry.get("number", "")),
        "pages": clean_text(entry.get("pages", "")),
        "publisher": clean_text(entry.get("publisher", "")),
        "doi": doi_link(entry.get("doi", "")),
        "recent_eligible": entry_type in RECENT_TYPES,
    }


# --------------------------------------------------
# Main conversion process
# --------------------------------------------------

def main():

    if not BIB_FILE.exists():
        raise FileNotFoundError(
            f"Bibliography not found: {BIB_FILE}"
        )

    parser = BibTexParser(
        common_strings=True,
        ignore_nonstandard_types=False,
    )

    with BIB_FILE.open(encoding="utf-8") as file:
        database = bibtexparser.load(file, parser=parser)

    publications = []
    seen_keys = set()

    for entry in database.entries:

        key = entry["ID"]

        if key in seen_keys:
            raise ValueError(
                f"Duplicate citation key: {key}"
            )

        seen_keys.add(key)

        if key in EXCLUDED_KEYS:
            continue

        publications.append(convert_entry(entry))

    if not publications:
        raise ValueError("No publications were generated.")

    publications.sort(
        key=lambda item: (
            -item["year"],
            -item["month"],
            item["title"].casefold(),
        )
    )

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(
            publications,
            file,
            ensure_ascii=False,
            indent=2,
        )

        file.write("\n")

    print(f"BibTeX entries read: {len(database.entries)}")
    print(f"Publications exported: {len(publications)}")
    print()

    for entry_type, category in CATEGORIES.items():

        count = sum(
            p["type"] == entry_type
            for p in publications
        )

        print(f"{category}: {count}")

    print()
    print(f"Output: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()