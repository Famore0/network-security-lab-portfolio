import hashlib
from pathlib import Path

sample = Path(__file__).parent / "samples" / "Procmon.exe"
data = sample.read_bytes()

print(f"File: {sample.name}")
print(f"Size: {len(data)} bytes")

for algorithm in ["md5", "sha1", "sha256"]:
    file_hash = hashlib.new(algorithm, data).hexdigest()
    print(f"{algorithm.upper()}: {file_hash}")