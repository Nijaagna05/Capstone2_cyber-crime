# Forensic Tool Comparison

**Evaluation status:** Desk-based comparison for planning. This is not a claim that the tools were executed or benchmarked in this project.

| Criterion | FTK Imager | Autopsy | Mobile tool (MOBILedit / SIMexplorer) |
|---|---|---|---|
| Primary role | Acquisition, preview, image handling, hashing | Open-source digital investigation and file-system analysis | Mobile/SIM data acquisition and analysis; exact support depends on device/tool/license |
| GUI | Windows desktop GUI | Desktop GUI | Vendor-specific GUI |
| Logging | Acquisition and processing logs are available; preserve exported logs | Ingest and case reports/logging features | Tool- and edition-dependent reports/logs |
| Format support | Common forensic image formats; verify current version documentation | Broad file-system and forensic artifact support; verify current version | Highly dependent on reader, SIM type, device, and software version |
| Deleted data | Can assist with preview/acquisition; deeper recovery commonly performed in analysis tools | Can identify deleted entries and analyze unallocated space where supported | Recovery depends on SIM/device condition and supported artifact types |
| Legal acceptability | Tool output alone does not establish admissibility | Tool output alone does not establish admissibility | Tool output alone does not establish admissibility |

## Practical evaluation checklist
For each tool actually tested, record:
- Exact product name, version, operating system, and license/edition.
- Input image/device type and test dataset.
- Steps and settings used.
- Whether the expected artifacts were found.
- Export format, logs, and hash verification.
- Limitations, errors, and reproducibility notes.

## Anti-forensics: file wiping
File wiping attempts to make deleted content unrecoverable by overwriting storage. Detection may include reviewing wiping-tool traces, event logs, file-system metadata, application artifacts, and inconsistencies in timelines. Detection is not guaranteed, especially on SSDs with TRIM, encrypted storage, or incomplete logs.

## Countermeasures
- Acquire promptly and document device state.
- Preserve originals and verify hashes.
- Use validated tools and repeatable procedures.
- Correlate file-system artifacts, logs, and timelines.
- State uncertainty; do not infer wiping solely from an absence of recoverable files.

**Note:** Confirm current feature support and legal requirements against the exact tool versions and applicable jurisdiction before submission.
