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


## Reference inventory expansion — 27 December 2026

The standalone repository now preserves the complete live source routing manifest snapshot as four partitioned twin registries under catalog/source-twin-registry/. The live manifest contains 3,450 data rows: Reference 520; Temporary-Reference 1,037; Creator-Hub-Live-CHL 1,882; streambay-video-platform 11. The separate central source index contains 3,448 rows, so the two-row discrepancy remains an explicit reconciliation item. 1,650 routing rows are marked for manual review.

A planned twin ID does not mean its original 3D model, texture, audio, animation or export exists. All reference mappings remain non-runtime-selectable until their independent asset packages pass all release gates.

## Verified workflow status

- Asset library validation run 52079425400: success (before the new twin-registry validator was added).
- Gift prototype build run 52079388998: success.
- Gift prototype build run 52079382973: success.
- Three earlier prototype build attempts in the same workflow history failed; later runs succeeded.
- A new validation run is required to verify the newly added source-twin registry check.

## Outstanding completion gates

1. Reconcile the 3,448-row central source index with the 3,450-row routing manifest.
2. Semantically review all 1,650 manual-review records and classify genuine asset media separately from code, documents, manifests and configuration.
3. Review the pinned-source rows and binary rights for all reference media; preserve unavailable source IDs without inventing replacements.
4. Author and approve the original asset packages across the feature matrix; current five gift models remain procedural prototypes.
5. Complete original animation/audio, accessibility/reduced-motion, size/performance and device QA.
6. Integrate approved originals into TIKORA using existing authentication, asset storage, APIs, and server-verified gift events; no runtime integration has yet been certified by this repository.
7. Confirm production behavior with the TIKORA host app and Admin Centre before marking any asset integrated.

**Do not describe this library as production-ready until these gates have evidence.**
