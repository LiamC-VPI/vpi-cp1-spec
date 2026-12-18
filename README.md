# VPI-CP1: 500-Year Analog-Digital Archival Specification

- **Live Studio (Zero-PII Volatile RAM):** https://coldprint.vpihive.com
- **100% Offline Single-File Air-Gap Suite:** https://coldprint.vpihive.com/airgap.html

## Deterministic Recovery Pipeline
Every `VPI-CP1` sheet encodes a UTF-8 JSON chunk (`v`, `i`, `n`, `d`, `sha256`) using triple-redundant encoding:
1. Vector `ISO/IEC 18004 QR-H` (30% damage tolerance)
2. Secondary `ISO/IEC 16022 ECC200 DataMatrix`
3. Human-readable Base64 block (`Base64 -> Reed-Solomon(32, 0x11d) -> zlib -> SHA-256`)

## Quick Verification
```bash
python3 verify_vpi_cp1.py sample_sheet.json
```
