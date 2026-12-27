#!/usr/bin/env python3
"""Validate original TIKORA procedural sound cues and basic signal integrity."""
import hashlib, json, math, struct, sys, wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "assets/sound-effects/procedural-original/manifest.json"
errors = []
try:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
except Exception as exc:
    print(f"FAIL manifest: {exc}")
    sys.exit(1)

assets = data.get("assets", [])
if len(assets) != 5:
    errors.append(f"expected 5 sound cues, found {len(assets)}")
if data.get("variant") != "tikora-original":
    errors.append("manifest variant must be tikora-original")
if data.get("networkAccess") is not False or data.get("paidServices") is not False:
    errors.append("generator must remain offline and no-cost")

for item in assets:
    asset_id = item.get("assetId", "<missing-id>")
    path = ROOT / item.get("file", "")
    if not path.is_file():
        errors.append(f"{asset_id}: missing WAV")
        continue
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != item.get("sha256"):
        errors.append(f"{asset_id}: SHA-256 mismatch")
    try:
        with wave.open(str(path), "rb") as wav:
            channels, width, rate = wav.getnchannels(), wav.getsampwidth(), wav.getframerate()
            frames, duration = wav.getnframes(), wav.getnframes() / wav.getframerate()
            if (channels, width, rate) != (2, 2, 48000):
                errors.append(f"{asset_id}: expected stereo PCM16 at 48kHz")
            if not (2.39 <= duration <= 2.41):
                errors.append(f"{asset_id}: expected approximately 2.4 seconds, got {duration:.3f}")
            pcm = wav.readframes(frames)
        samples = struct.unpack("<" + "h" * (len(pcm) // 2), pcm)
        if not samples:
            errors.append(f"{asset_id}: no audio samples")
            continue
        peak = max(abs(s) for s in samples) / 32768.0
        rms = math.sqrt(sum((s / 32768.0) ** 2 for s in samples) / len(samples))
        dc = abs(sum(samples) / len(samples)) / 32768.0
        clipped = sum(1 for s in samples if abs(s) >= 32767)
        if peak > 0.95:
            errors.append(f"{asset_id}: peak too high ({peak:.4f})")
        if rms < 0.001 or rms > 0.40:
            errors.append(f"{asset_id}: RMS outside safe prototype range ({rms:.4f})")
        if dc > 0.02:
            errors.append(f"{asset_id}: DC offset too high ({dc:.4f})")
        if clipped:
            errors.append(f"{asset_id}: {clipped} clipped samples")
        print(f"CHECK {asset_id}: peak={peak:.4f} RMS={rms:.4f} DC={dc:.5f} clipped={clipped}")
    except Exception as exc:
        errors.append(f"{asset_id}: invalid WAV: {exc}")
    if item.get("status") != "draft":
        errors.append(f"{asset_id}: lifecycle must remain draft")
    if item.get("rightsStatus") != "originally-synthesized-by-tikora-build-script":
        errors.append(f"{asset_id}: unexpected rights/provenance status")

if errors:
    print("\n".join("FAIL " + error for error in errors))
    sys.exit(1)
print(f"PASS: {len(assets)} original TIKORA WAV cues; hashes, WAV metadata and signal-integrity gates verified.")
