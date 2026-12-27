# Production Status

**Current state:** Standalone repository foundation restored and organized. Production asset completion is still in progress.

## Present in this repository

- Asset taxonomy, art direction and review standards.
- Production catalogue, historical reference gift index and reference-twin map.
- Source repository audit, rights boundaries, and TIKORA integration contract.
- Five independently authored gift prototype briefs.
- Blender procedural prototype generator and build-package validator.
- Catalogue/provenance validator, JSON schemas and GitHub Actions workflows.

## What the pipeline produces

The Blender workflow builds editable `.blend` sources, GLB models, transparent PNG previews and SHA-256 manifests for five procedural gift prototypes. The workflow publishes these as a temporary build artifact; it does not automatically approve or deploy them to TIKORA production.

These procedural models are prototype geometry, not final photorealistic hero assets. They require professional modeling/material refinement, authored animation clips, original sound masters, mobile/desktop performance tests, accessibility review, rights review and integration QA.

## Build and validate

From the repository root:

```bash
python tooling/validate_library.py
blender --background --python tooling/blender/build_gift_assets.py
python3 tooling/validate_gift_build.py
```

GitHub Actions provides:
- **Asset Library Validation** — checks catalogue structure and provenance on relevant pushes and pull requests.
- **Build Gift Asset Prototypes** — builds and validates the five procedural prototypes and uploads a 30-day workflow artifact.

## Safe production rule

Only assets with status `approved`, `optimized` and `integrated`, complete provenance and a verified QA record may be served in production. Prototype outputs remain excluded from the production catalogue. Do not introduce a parallel TIKORA identity, wallet, gift ledger or storage project.
