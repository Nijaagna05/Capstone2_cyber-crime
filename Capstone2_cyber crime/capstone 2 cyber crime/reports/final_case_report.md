# Case Eclipse: Digital Evidence Recovery from a Tampered Laptop and Damaged SIM Card

**Assignment:** Assignment 4 – Unit 4: Forensic Tools and Processing of Electronic Evidence  
**Student:** Nijaagna  
**Roll number:** 2301730196  
**Report status:** Demonstration scaffold — synthetic data only  
**Date:** 1 December 2026

## 1. Objective and scope
The objective is to demonstrate a repeatable workflow for examining a potentially compromised laptop and damaged SIM card, including acquisition planning, integrity verification, artifact recovery, tool evaluation, anti-forensics discussion, and reporting.

This repository currently contains synthetic training fixtures only. No real laptop or SIM was examined.

## 2. Scene overview
The scenario describes a laptop suspected of containing deleted or hidden files and a damaged SIM card suspected of containing communications. In a real investigation, the examiner would document the scene, device condition, power/network state, identifiers, authorization, and all handling before acquisition.

## 3. Disk imaging and integrity
A real examination should use a validated acquisition tool (for example, FTK Imager or `dd` in an appropriate controlled workflow), with write-blocking where appropriate. Record the source and destination, acquisition settings, tool version, start/end times, errors, and SHA-256 values.

The included `evidence/disk_image/simulated_disk_image.txt` is a text fixture, not a forensic image. Its SHA-256 is recorded in `logs/sample_hash_run.txt` and `evidence/metadata/evidence_ledger.csv`. This demonstrates hashing only; it does not demonstrate disk imaging, partition analysis, or slack-space recovery.

## 4. SIM and mobile evidence
The file `evidence/sim/simulated_sim_extraction.csv` contains five synthetic entries: two contacts, two SMS records, and one call-log record. These demonstrate how exported artifacts may be organized. They were not extracted from a physical SIM card.

Potential challenges include physical damage, reader compatibility, SIM security mechanisms, limited storage, overwritten records, unsupported formats, and anti-forensic deletion. Any conclusion must be tied to the actual extraction method and tool limitations.

## 5. Deleted and compressed file recovery
Three synthetic text files are included under `evidence/recovered/`. The ledger records their hashes and status. No deleted, renamed, or compressed files were recovered from an actual storage device.

In a practical workflow, use a working copy and suitable tools such as Autopsy, Recuva, or PhotoRec. Record original path, allocated/deleted status, timestamps, file type, hash, export method, and recovery limitations. Avoid treating file names or extensions alone as proof of content.

## 6. Evidence metadata and ledger
See `evidence/metadata/evidence_ledger.csv`. The ledger includes evidence ID, item, source, SHA-256, format, status, timestamp, examiner/recovery method, and notes. Update it with the actual collection time and method for every practical artifact.

## 7. Tool evaluation
A desk-based comparison of FTK Imager, Autopsy, and mobile forensic tools is provided in `tool_evaluation/comparison.md`. It is not a controlled test. A final practical report should record exact versions, test inputs, settings, results, logs, supported formats, and reproducibility.

## 8. Anti-forensics and countermeasures
File wiping is one anti-forensic technique: it attempts to overwrite deleted data to hinder recovery. Possible investigative leads include wiping-tool traces, event logs, file-system metadata, and timeline inconsistencies. Absence of recoverable data alone does not prove wiping. SSD TRIM, encryption, and incomplete logging can limit conclusions.

Countermeasures include prompt authorized acquisition, write-blocking where suitable, verified hashes, preservation of originals, validated tools, independent corroboration, and transparent documentation of uncertainty.

## 9. Screenshots
No screenshots are fabricated or included. Add genuine screenshots from your own practical session in `screenshots/`, with descriptive filenames and redaction of unrelated personal information.

## 10. Legal and ethical considerations
Obtain valid search/examination authorization and follow institutional and applicable legal procedures. Maintain chain of custody, restrict access, preserve originals, document transfers, and protect unrelated personal data. Admissibility depends on jurisdiction, authorization, integrity, methods, examiner competence, and the applicable rules of evidence; a tool report alone does not guarantee admissibility.

## 11. Conclusion
The repository demonstrates a documented structure, synthetic SIM-style records, sample recovered-file fixtures, SHA-256 hashing, an evidence ledger, and a reproducible quality-check workflow. It does not establish findings about a real laptop or SIM. Practical acquisition, tool testing, genuine screenshots, and final examiner-specific conclusions remain to be completed in an authorized lab.

## Appendix A — Reproducibility
Run from the repository root:

```bash
python3 scripts/hash_verify.py evidence/disk_image/simulated_disk_image.txt
python3 scripts/build_evidence_ledger.py
```

The scripts use Python's standard library.
