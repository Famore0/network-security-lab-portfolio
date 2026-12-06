from pathlib import Path
import pefile

sample = Path(__file__).parent / "samples" / "Procmon.exe"
pe = pefile.PE(str(sample))

print(f"File: {sample.name}")
print("Entry point (RVA):", hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint))
print("Preferred image base:", hex(pe.OPTIONAL_HEADER.ImageBase))

print("\nImported DLLs and first five functions from each:")

imports = getattr(pe, "DIRECTORY_ENTRY_IMPORT", [])

if not imports:
    print("No standard import table found.")

for entry in imports:
    print(f"\nDLL: {entry.dll.decode()}")

    for function in entry.imports[:5]:
        if function.name:
            print("  -", function.name.decode())
        else:
            print("  - Ordinal:", function.ordinal)

pe.close()