#!/usr/bin/env python3
"""Standalone VPI-CP1 Multi-Sheet Chunk Reassembler & SHA-256 Verifier."""
import base64, hashlib, json, sys, zlib

def verify_chunks(paths):
    chunks, total_n, expected_sha = {}, 0, ""
    for p in paths:
        obj = json.load(open(p, "r", encoding="utf-8"))
        assert obj.get("v") == "VPI-CP1", f"{p}: Not a VPI-CP1 payload"
        chunks[int(obj["i"])] = obj["d"]
        total_n = int(obj["n"])
        if obj.get("sha256"): expected_sha = obj["sha256"]
    assert total_n and len(chunks) == total_n, "Incomplete multi-sheet binder"
    raw = zlib.decompress(base64.b64decode("".join(chunks[i] for i in range(1, total_n + 1))))
    actual_sha = hashlib.sha256(raw).hexdigest()
    assert not expected_sha or actual_sha == expected_sha, "SHA-256 mismatch"
    print(f"[VERIFIED] {total_n} sheet(s) | SHA-256: {actual_sha}")
    print(raw.decode("utf-8", errors="replace"))

if __name__ == "__main__":
    verify_chunks(sys.argv[1:])
