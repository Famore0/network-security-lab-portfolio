# Week 4 - Malicious Software

A virus attaches to a host file and spreads when infected code runs. A worm can propagate between systems without a user opening an infected file. A trojan presents itself as legitimate software, spyware collects information, and a rootkit conceals activity or access. Ransomware can encrypt data and disrupt access to support extortion.

## Section 1 - File integrity checker

I ran `file_integrity.py` using Python 3.13 on Windows. It scanned three sample text files and saved their relative filenames, SHA-256 hashes and UTC baseline timestamp in `baseline.csv`. The terminal output (evidence/file-integrity.txt) records the three hashes.

A content hash can reveal changes even when a file has the same size or its modification time has been reset, a changed hash indicates different contents; it does not establish whether the change is malicious. A trusted initial baseline and protection of the CSV are necessary, since changing the baseline could conceal tampering, a rootkit could also interfere with what the checker reads.

After a legitimate update, changes should be checked against the authorised update before replacing the baseline, keeping the previous baseline provides a record for investigation.


## Section 2 - Detecting suspicious file changes

I ran `detect_changes.py` before editing the files. All three matched the baseline. I then added a line to `sample_files/notes.txt` and ran the checker again, it reported `MODIFIED: notes.txt`, with two files unchanged. The before and after (evidence/change-detection.txt) records both checks. The script also supports detecting added and deleted files, although this run tested a modification.

Integrity checking can complement antivirus scanning by finding changes without needing a known malware signature. It cannot decide whether a change is legitimate, and it relies on a trusted baseline and accurate file access, a kernel-level rootkit could interfere with those reads. A possible extension would restore a verified backup after investigation, while retaining the changed file as evidence.


## Section 3 - Signature-based malware detection

I ran `signature_scan.py` using the worksheet's five patterns. The script created and read three text samples. The output (evidence/signature-scan.txt) shows five matches in `harmless_matches.txt` and no matches in the other two files. The samples were read as text and never executed.

The flagged file contains harmless documentation examples, demonstrating false positives, the split expression in `split_pattern.txt` is not matched because the scanner does not reconstruct strings or analyse behaviour. This illustrates a limitation of these literal patterns; the sample itself is not malware. Polymorphic or metamorphic code can change its representation, making fixed signatures less reliable, behavioural monitoring can complement signatures by examining actions, while still requiring investigation to distinguish legitimate activity.


## Section 4 - Worm propagation simulation

I ran `worm_simulation.py` with 60 simulated hosts, eight rounds and random seed 42. Each infected host selected random targets, and newly infected hosts started making attempts in the following round the output (evidence/worm-simulation.txt) compares two attempts, four attempts and a limit of one attempt per infected host per round.

With two attempts, all 60 hosts were infected by round 7. Doubling this to four attempts reached all hosts by round 4. Limiting attempts to one left 53 hosts infected after round 8, rate limiting slowed spread without removing infections. The script saved the four-attempt scenario to `worm_events.csv` for the monitoring exercise.

The model assumes every host is susceptible and has no recovery, patching or segmentation. It demonstrates propagation rather than predicting real outbreak timings, a local-subnet strategy could favour nearby reachable systems; this model uses random targets without subnets. Rate limiting alone delayed spread here, while segmentation, patching and isolation would address other parts of the process. No real network traffic was generated.


## Section 5 - Countermeasure design challenge

I ran `monitoring_prototype.py`, which reuses the file comparison and signature scanning functions and reads the simulated event CSV from Section 4. It counts outbound attempts for each simulated host in each round and flags counts greater than three, it logs the combined findings to `monitor_alerts.csv`.

The output (evidence/monitoring-prototype.txt) shows one file-change alert, one signature-file alert and 315 simulated outbound-rate alerts, giving 317 records in total. Raising the threshold to more than four attempts per round produced no outbound-rate alerts, because each active simulated host made exactly four attempts. This demonstrates threshold sensitivity within this particular scenario. It does not measure detection accuracy on real traffic.

My layered defence plan is:

- Prevention: patch vulnerable services, restrict privileges, segment networks and train users to recognise suspicious downloads and messages.
- Detection: protect and compare trusted file baselines, combine signature checks with host and network activity monitoring, and retain logs for investigation. Tune thresholds against normal workloads to reduce false alarms.
- Mitigation and recovery: investigate alerts, isolate affected hosts, preserve evidence and restore verified clean backups after addressing the cause. Test the recovery process in advance.

The prototype performs detection and logging; the containment and recovery steps are proposed measures. Its signature alert is a known harmless match, so automatic action on every alert would be inappropriate, the network check reads synthetic attempts per round, rather than live connections. A learned anomaly detector would also need representative training data and separate validation before its alerts could be trusted.


## Reflection

The file checker detected my edit even though it had no malware signature. The signature exercise showed how harmless text can trigger alerts and how a split expression can evade simple patterns. The propagation model made the effect of scanning rate clearer, and the final prototype showed why combining evidence is useful. A next improvement would be to test thresholds against a mix of normal workloads and simulated suspicious activity before deciding when to alert or isolate a host.
