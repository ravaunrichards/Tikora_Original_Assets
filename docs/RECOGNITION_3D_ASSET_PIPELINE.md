# TIKORA Numbered Recognition 3D Concepts

This pipeline produces separate editable 3D concept packages for all 50 gifter levels and ranking positions 1–10.

## Build

The workflow `.github/workflows/build-recognition-prototypes.yml` installs Blender, runs `tooling/blender/build_recognition_assets.py`, verifies all outputs with `tooling/validate_recognition_build.py`, registers the concept entries in `catalog/ASSET_CATALOG.json`, and publishes the generated packages to their owning collection folders.

Each package contains:
- `source.blend` — editable Blender scene;
- `model.glb` — interactive 3D model with embedded materials;
- `preview.png` — static fallback;
- `manifest.json` — identity, lifecycle state, byte counts and SHA-256 checksums.

## Lifecycle and release controls

All generated badges and ribbons remain `concept` assets. Procedural geometry does not constitute art approval, legal clearance, accessibility approval, or device-performance verification. Do not change lifecycle to `approved`, `optimized`, or `integrated` until the relevant human review and QA evidence has been recorded. Existing SVG badges and ribbons remain available as fallbacks.

The 50 gifter levels retain the existing TIKORA level numbering; the first 10 ranking positions have individually numbered 3D concepts. Higher ranking positions continue using the existing numbered SVG ribbon until additional 3D positions are authored and approved.
