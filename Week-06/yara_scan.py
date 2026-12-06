from pathlib import Path
import yara

folder = Path(__file__).parent
sample = folder / "samples" / "Procmon.exe"
rule_file = folder / "contains_http.yar"

rules = yara.compile(filepath=str(rule_file))
matches = rules.match(str(sample))

print(f"File: {sample.name}")
print(f"Matching rules: {matches}")
