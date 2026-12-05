"""Build the Madhyandina chapters from pinned, line-addressable Wikisource revisions."""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "scripts" / "madhyandina_sources.json"
LICENSE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"
CHANGES = ("Numbered Saṃhitā passages extracted from the chapter. Line margins, "
           "footnotes, and editorial note markers removed. Source spellings and accents retained.")
NOTES = {
    (4, 6): "The pinned transcription has a Latin j in द्यावा॑पृथि॒वीभ्या॒j.",
    (4, 13): "The pinned transcription has a Latin j in अ॒jहो॒मुचः॒.",
    (16, 37): "The first, accented reading is transcribed. The source repeats this number.",
    (20, 15): "This mantra appears without accent marks in the source transcription.",
    (24, 25): "The source identifies the mantra in its heading and omits the terminal number.",
}


def fetch_page(chapter):
    parameters = urlencode({
        "action": "query", "prop": "revisions", "revids": chapter["revision_id"],
        "rvprop": "ids|content", "rvslots": "main", "format": "json", "formatversion": 2,
    })
    request = Request("https://sa.wikisource.org/w/api.php?" + parameters, headers={
        "User-Agent": "VedicScriptures/1.0 (https://github.com/vedicscriptures/yajurveda; vedic.scriptures@outlook.com)"
    })
    with urlopen(request, timeout=90) as response:
        page, = json.load(response)["query"]["pages"]
    return page


def extract_chapter(chapter, page):
    revision, = page["revisions"]
    if revision["revid"] != chapter["revision_id"] or page["title"] != chapter["page_title"]:
        raise ValueError(f"Unexpected Wikisource revision for chapter {chapter['adhyaya']}")
    lines = revision["slots"]["main"]["content"].splitlines()
    adhyaya = chapter["adhyaya"]
    mantras = []
    previous_end = 0
    for number, span in enumerate(chapter["mantra_lines"], 1):
        first, _, last = span.partition("-")
        start, end = int(first), int(last or first)
        if not previous_end < start <= end <= len(lines):
            raise ValueError(f"Invalid source range {span} for {adhyaya}.{number}")
        previous_end = end
        text = "\n".join(line.strip() for line in lines[start - 1:end] if line.strip())
        text = re.sub(r"<ref\b[^>]*>.*?</ref>", "", text, flags=re.DOTALL).strip()
        if (adhyaya, number) in {(7, 3), (9, 31), (24, 37)}:
            text = text.split(" (", 1)[0].rstrip()
        if (adhyaya, number) == (8, 55):
            text = text.removeprefix("(१)")
        if not text or re.search(r"[<>\[\]{}]|https?://", text):
            raise ValueError(f"Unexpected wikitext at {adhyaya}.{number}")
        terminal = re.search(r"[।॥]\s*([०-९](?:\s*[०-९])*)[।॥\s]*$", text)
        if (adhyaya, number) != (24, 25) and (not terminal or int("".join(terminal[1].split())) != number):
            raise ValueError(f"Expected printed mantra number {adhyaya}.{number}")
        verse = {"number": number, "text": text}
        if (adhyaya, number) in NOTES:
            verse["source_note"] = NOTES[adhyaya, number]
        mantras.append(verse)

    revision_id = revision["revid"]
    return {
        "number": adhyaya, "mantra_count": len(mantras),
        "source": {
            "title": page["title"], "attribution": "Sanskrit Wikisource contributors",
            "revision_id": revision_id, "url": f"https://sa.wikisource.org/w/index.php?oldid={revision_id}",
            "license": "CC BY-SA 4.0", "license_url": LICENSE_URL, "changes": CHANGES,
        },
        "mantras": mantras,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, help="Cache the MediaWiki page JSON by pinned revision ID")
    args = parser.parse_args()
    if args.cache:
        args.cache.mkdir(parents=True, exist_ok=True)
    chapters = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if [c["adhyaya"] for c in chapters] != list(range(1, 41)):
        raise ValueError("Expected the 40 chapters of the Madhyandina edition")
    result = []
    for chapter in chapters:
        path = args.cache / f"{chapter['revision_id']}.json" if args.cache else None
        if path and path.exists():
            page = json.loads(path.read_text(encoding="utf-8"))
        else:
            page = fetch_page(chapter)
            if path:
                path.write_text(json.dumps(page, ensure_ascii=False), encoding="utf-8")
        result.append(extract_chapter(chapter, page))
    if sum(book["mantra_count"] for book in result) != 1975:
        raise ValueError("Expected 1,975 mantras in the selected revisions")
    output = ROOT / "editions" / "madhyandina" / "chapters"
    output.mkdir(parents=True, exist_ok=True)
    for book in result:
        path = output / f"{book['number']:02d}.json"
        path.write_text(json.dumps(book, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
