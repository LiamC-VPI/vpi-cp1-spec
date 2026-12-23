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
git clone https://github.com/LiamC-VPI/vpi-cp1-spec.git
cd vpi-cp1-spec
python3 verify_vpi_cp1.py sample_sheet.json
```

---

### VPI Sovereign Ecosystem

| Service | Live Endpoint | Focus |
| :--- | :--- | :--- |
| **VPI Going Dark** | [dark.vpihive.com](https://dark.vpihive.com) | Zero-disk `POSIX mlock()` RAM secret vault & `.ots` Proof-of-Burn |
| **VeriTempus** | [veritempus.com](https://veritempus.com) | Zero-knowledge `SHA-256` & Bitcoin OpenTimestamps notary |
| **VPI ColdPrint** | [coldprint.vpihive.com](https://coldprint.vpihive.com) | 500-year `QR-H + ECC20` analog-digital archival studio |
| **VPI Legacy Vault** | [legacy.vpihive.com](https://legacy.vpihive.com) | Scottish Confirmation, executor duties & UK Letters of Wishes |
| **VPi Solutions** | [vpi.vpihive.com](https://vpi.vpihive.com) | Pre-flight AI security guard & startup code audits |
| **Threshold Walker** | [thresholdwalker.org](https://thresholdwalker.org) | Sovereign Sentinel, Highland orbital telemetry & 11-volume forensic ledger |
