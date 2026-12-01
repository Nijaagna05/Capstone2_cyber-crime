# Setup and Reproduction

## Requirements
- Python 3.9 or newer (standard library only for included scripts)
- Git
- Optional practical tools: FTK Imager, Autopsy, and a mobile/SIM forensic tool such as MOBILedit or SIMexplorer. Availability and licensing vary.

## Run the included synthetic demonstration

From the repository root:

```bash
python3 scripts/hash_verify.py evidence/disk_image/simulated_disk_image.txt
python3 scripts/build_evidence_ledger.py
```

The hash utility prints a SHA-256 digest. The ledger utility rebuilds `evidence/metadata/evidence_ledger.csv` for files in the synthetic `evidence/recovered/` folder. It does not acquire or recover data from a device.

## Practical workflow for an authorized lab

1. Record case ID, examiner, date/time, device make/model, serial number, condition, and authorization.
2. Photograph the device and document its state before handling.
3. Use a write blocker where appropriate and acquire a forensic image with a validated tool.
4. Record acquisition tool/version/settings and source and image SHA-256 values.
5. Verify the image hash; preserve the original image as read-only and analyze a working copy.
6. Use Autopsy or another suitable tool to inspect partitions, file systems, deleted entries, unallocated space, and slack space where supported.
7. Export recovered artifacts to a separate folder; calculate hashes and record metadata.
8. For SIM work, use a supported reader/tool and document the exact method, limitations, and any physical damage.
9. Capture genuine screenshots showing the tool, relevant settings, results, and timestamps. Avoid exposing unrelated personal data.
10. Maintain chain-of-custody records and include limitations in the report.

Do not connect or examine a device unless you have explicit authorization.
