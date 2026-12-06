import re
from pathlib import Path

folder = Path(__file__).parent
sample = folder / "samples" / "Procmon.exe"
output = folder / "evidence" / "strings.txt"

data = sample.read_bytes()

# Find printable ASCII sequences at least four characters long.
matches = re.findall(rb"[ -~]{4,}", data)
strings = [value.decode("ascii") for value in matches]

output.write_text("\n".join(strings), encoding="utf-8")

print(f"File: {sample.name}")
print(f"Strings found: {len(strings)}")
print("First 20 strings:\n")

for text in strings[:20]:
    print(text)

print("\nAll extracted strings saved to evidence/strings.txt")