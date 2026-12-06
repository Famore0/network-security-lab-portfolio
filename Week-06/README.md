# Week 6 - Static Binary Analysis

## Setup and running

This lab performs static analysis of the trusted Microsoft Sysinternals executable `Procmon.exe`. The sample is read as data and is not executed.

The initial exercises used Python 3.15.1. The PE inspection and YARA exercises were completed using Python 3.13.17, with the dependencies recorded in `requirements.txt`.

Download Process Monitor from Microsoft extract the ZIP and place `Procmon.exe` inside `samples/`. 

To reproduce the exercises on Windows using uv, open PowerShell in the `week-06` folder:

```powershell
uv python install 3.13
uv venv --python 3.13 --seed .venv313
$pythonExe = (Resolve-Path .\.venv313\Scripts\python.exe).Path
& $pythonExe -m pip install -r requirements.txt
```

Run the individual exercises:

```powershell
& $pythonExe .\hash_analysis.py
& $pythonExe .\hash_change.py
& $pythonExe .\extract_strings.py
& $pythonExe .\inspect_pe.py
& $pythonExe .\yara_scan.py
```

Run the combined workflow:

```powershell
& $pythonExe .\static_triage.py
```

The `evidence` folder contains my recorded results. The hash-change exercise creates a separate modified copy, which must not be executed.


## Section 1 - File hashes

I ran `hash_analysis.py` against the Microsoft Sysinternals executable `Procmon.exe`. The script reads the file as raw bytes and calculates MD5, SHA-1 and SHA-256 hashes using Python's `hashlib` module.

The output in `evidence/hashes.txt` records a file size of 4,260,144 bytes and the three fingerprints. MD5 produces 32 hexadecimal characters, SHA-1 produces 40, and SHA-256 produces 64.

Hashes allow analysts to compare files, identify previously analysed samples and detect changes against a trusted baseline. SHA-256 provides stronger collision resistance than MD5 and SHA-1, which have known weaknesses.

A hash does not explain a program's behaviour or prove that it is malicious. An unfamiliar hash requires further investigation rather than automatically indicating a threat.

### File-change experiment

I ran `hash_change.py`, which created `Procmon_modified.bin` by flipping one bit in the original executable's final byte. The original `Procmon.exe` was left unchanged.

The results in `evidence/hash-change.txt` show that both files remained 4,260,144 bytes, while MD5, SHA-1 and SHA-256 all produced different hashes. This illustrates the avalanche effect: a small input change can substantially change the resulting fingerprint.

The experiment shows why file size alone cannot establish integrity. Comparing a file's hash against a trusted baseline can detect content changes, but it cannot determine whether those changes were authorised or malicious. The modified copy was created only for this comparison and was not executed.

## Section 2 - String extraction

I ran `extract_strings.py` against the original `Procmon.exe`. It extracted 26,852 printable ASCII sequences of at least four characters. The terminal output is saved in `evidence/string-extraction.txt`, and the complete list is in `evidence/strings.txt`.

The extracted text includes:

- PE section names such as `.text`, `.rdata` and `.rsrc`.
- Windows DLL names, including `WS2_32.dll` and `VERSION.dll`.
- Microsoft URLs associated with documentation and certificate information.
- Build paths such as `C:\__w\1\s\exe\Win32\Release\Procmon.pdb`, referencing a debugging-symbol file.

These strings provide clues for further investigation. A DLL name appearing in the text does not establish that it is imported or used, and a URL does not prove that the program contacted it.

Many matches are incidental printable bytes. This script also misses UTF-16 text, encoded strings and information only available during execution. String extraction therefore supports initial triage rather than establishing whether a file is malicious.

## Section 3 - PE headers and imports

I used `pefile` to inspect the original executable without running it. The results are saved in `evidence/pe-inspection.txt`.

The entry point RVA was `0xaaa30`, and the preferred image base was `0x400000`. The RVA identifies the entry point relative to the loaded image's base address. The preferred base is not necessarily the actual loading address, since Windows may relocate the image.

The standard import table listed 16 DLLs. Examples include:

- `WS2_32.dll`: socket functions such as `bind`, `accept` and `closesocket`, indicating networking capabilities.
- `USER32.dll`: functions associated with the Windows user interface.
- `ADVAPI32.dll`: functions including `RegSetValueExW`, which supports writing registry values.
- `VERSION.dll`: functions for retrieving file-version information.

These capabilities can appear in legitimate applications and malicious software. Their presence alone does not establish malicious behaviour or prove that a function executed.

The script displays only the first five functions from each DLL. This limits the displayed detail, and standard import inspection can also miss functions resolved dynamically during execution.

During setup, the managed Python installation rejected package installation. Creating a project virtual environment allowed `pefile` to be installed separately.

## Section 4 - YARA analysis

I used yara-python 4.5.4 to compile `contains_http.yar` and scan the original executable. The rule matches the case-sensitive ASCII string `http` anywhere in the file.

The output in `evidence/yara-scan.txt` shows that `Procmon.exe` matched `ContainsHTTP`.

This establishes that the specified pattern appears in the executable. It does not prove malicious behaviour or show that the program contacted a URL. The result requires interpretation alongside the other static-analysis findings.

## Section 5 - Combined static triage

I ran `static_triage.py` to combine hashing, string extraction, PE inspection, potential indicator extraction and YARA matching. The output is saved in `evidence/static-triage.txt`.

The hashes, 26,852 extracted strings, entry point and 16 imported DLLs matched the individual exercises. The executable also matched the `ContainsHTTP` rule.

The script extracted 15 unique URL candidates. The displayed examples included Microsoft certificate and revocation-list references, alongside a Windows settings schema URL. These references do not establish that the executable contacted those addresses.

Some URL candidates contained trailing characters, showing that a regular expression can capture surrounding printable bytes. These results require manual validation before being used as indicators.

The two IPv4-like strings were `2.0.0.0` and `6.0.0.0`. Although they resemble addresses, they could represent version numbers. The extraction pattern does not validate address ranges or establish their purpose.

Combining these techniques produces a useful initial file profile. However, the workflow reads static file contents without executing the sample or observing network traffic. Its findings provide investigation leads rather than a malware verdict.

## Reflection

The one-bit modification demonstrated why checking file size alone is insufficient, both files had the same size but different hashes. The YARA result also showed that successfully matching a pattern does not make that pattern a reliable malware detector.

Combining the techniques helped connect file identity, structure and embedded content. However, the URL fragments and possible version numbers showed why automated extraction needs manual interpretation, static findings suggest capabilities and investigation leads without proving runtime behaviour.

The setup problems highlighted the importance of isolated environments and compatible package versions. A useful next improvement would be extracting UTF-16 strings alongside ASCII, then comparing whether this reveals additional meaningful information.