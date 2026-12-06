import hashlib
import re
from pathlib import Path

import pefile
import yara

folder = Path(__file__).parent
sample = folder / "samples" / "Procmon.exe"
data = sample.read_bytes()

print(f"File: {sample.name}")
print(f"Size: {len(data)} bytes")

# 1. Calculate file hashes.
print("\n=== Hashes ===")
for algorithm in ["md5", "sha1", "sha256"]:
    print(f"{algorithm.upper()}: {hashlib.new(algorithm, data).hexdigest()}")

# 2. Extract printable ASCII strings.
strings = [
    value.decode("ascii")
    for value in re.findall(rb"[ -~]{4,}", data)
]

print(f"\n=== Strings: {len(strings)} found; first 10 shown ===")
for text in strings[:10]:
    print(text)

# 3. Inspect PE headers and imported DLLs.
print("\n=== PE information ===")
pe = pefile.PE(str(sample))
print("Entry point (RVA):", hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint))
print("Preferred image base:", hex(pe.OPTIONAL_HEADER.ImageBase))

for entry in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []):
    print("Imported DLL:", entry.dll.decode())

pe.close()

# 4. Extract possible indicators for manual review.
text = "\n".join(strings)
urls = sorted(set(re.findall(r"https?://[^\s\"'<>\\{}]+", text)))
ip_candidates = sorted(set(re.findall(
    r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text
)))

print("\n=== Potential indicators: manual review required ===")
print(f"URL candidates ({len(urls)}); first 10:", urls[:10])
print(f"IPv4-like strings ({len(ip_candidates)}); first 10:", ip_candidates[:10])

# 5. Apply the YARA rule.
print("\n=== YARA ===")
rules = yara.compile(filepath=str(folder / "contains_http.yar"))
print("Matching rules:", rules.match(str(sample)))