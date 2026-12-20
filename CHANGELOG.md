# Changelog

All important changes to this project are written here.

## 0.1.0 - 2026-12-20

First release.

Added:
- PAN check with holder type lookup
- IFSC check with bank code lookup
- Mobile number check that strips +91, 91 and 0 prefixes
- Pincode check with postal zone lookup
- Aadhaar check with Verhoeff checksum and masking
- GSTIN check with state code, embedded PAN and mod 36 checksum
- Vehicle number check for standard and BH series
- `check_*` functions that return a result object with a reason
- Command line tool: `indiavalidate pan ABCPE1234F`

Notes:
- Format check only. It cannot tell if an ID is real or active.
- No dependencies at runtime, Python 3.9 and above.
