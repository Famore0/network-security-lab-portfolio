"""Week 4, Section 3: scan inert text examples using the worksheet patterns.

This script reads sample text. It does not execute any sample contents.
"""

from pathlib import Path
import re


SAMPLE_FOLDER = Path(__file__).resolve().parent / "signature_samples"
SIGNATURES = [r"eval\(", r"base64\.b64decode", r"socket\.connect", r"exec\(", r"import os"]

# These are text fixtures, not executable Python files.
SAMPLES = {
    "clean.txt": 'message = "Hello from the lab"\nprint(message)\n',
    "harmless_matches.txt": (
        "Documentation examples only. None of these lines is executed.\n"
        "The expression eval('2 + 2') evaluates a simple calculation.\n"
        "The name base64.b64decode describes a decoding function.\n"
        "The text socket.connect is a connection-related pattern.\n"
        "The expression exec('print(1)') is an example in this document.\n"
        "The statement import os is a common legitimate import.\n"
    ),
    "split_pattern.txt": (
        "This inert example splits a function name into two strings.\n"
        'function_name = "ev" + "al"\n'
        "The scanner does not join strings or analyse program behaviour.\n"
    ),
}


def scan_text(text):
    matches = []
    for pattern in SIGNATURES:
        for match in re.finditer(pattern, text):
            line = text.count("\n", 0, match.start()) + 1
            matches.append((line, pattern))
    return sorted(matches)


def main():
    print("Section 3 - Signature-based detection")
    SAMPLE_FOLDER.mkdir(exist_ok=True)
    for filename, contents in SAMPLES.items():
        path = SAMPLE_FOLDER / filename
        if not path.exists():
            path.write_text(contents, encoding="utf-8")

    files = sorted(SAMPLE_FOLDER.glob("*.txt"))
    flagged_files = 0
    total_matches = 0
    for path in files:
        matches = scan_text(path.read_text(encoding="utf-8"))
        if matches:
            flagged_files += 1
            total_matches += len(matches)
            print("FLAGGED:", path.name)
            for line, pattern in matches:
                print(f"  Line {line}: {pattern}")
        else:
            print("NO MATCH:", path.name)

    print(f"Summary: {len(files)} files scanned, {flagged_files} flagged, {total_matches} pattern matches")
    print("A match needs investigation; harmless documentation can trigger these patterns.")
    print("No match does not prove safety. Split or rewritten expressions can evade literal patterns.")
    print("All sample contents were read as text and were not executed.")


if __name__ == "__main__":
    main()
