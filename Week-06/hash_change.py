import hashlib
from pathlib import Path

samples = Path(__file__).parent / "samples"
original = samples / "Procmon.exe"
modified = samples / "Procmon_modified.bin"

original_data = original.read_bytes()
modified_data = bytearray(original_data)

# Flip one bit in the final byte.
modified_data[-1] ^= 1
modified.write_bytes(modified_data)

print(f"Original size: {len(original_data)} bytes")
print(f"Modified size: {len(modified_data)} bytes")
print("Original executable unchanged.")

for algorithm in ["md5", "sha1", "sha256"]:
    before = hashlib.new(algorithm, original_data).hexdigest()
    after = hashlib.new(algorithm, modified_data).hexdigest()

    print(f"\n{algorithm.upper()}")
    print(f"Original: {before}")
    print(f"Modified: {after}")
    print(f"Hashes different: {before != after}")