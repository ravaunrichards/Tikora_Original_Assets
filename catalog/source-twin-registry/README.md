# Source Twin Registry

This directory records a planned TIKORA-original twin for every file path in the current central reference routing manifest. These rows preserve source provenance and make review/switching work traceable; they do **not** mean that 3D models, textures, animations, sound, or production-ready replacements have already been authored.

- Source manifest: https://github.com/ravaunrichards/Tikora-References/blob/main/manifests/CATEGORY-ROUTING-MANIFEST.csv
- Snapshot date: 2026-12-27
- Rows: 3450
- Every row has asset_status=planned, default_variant=tikora-original and runtime_selectable=false.
- source_git_blob_sha is a Git blob SHA copied from the source manifest, not a SHA-256 hash.
- rights_status is reference-only-or-unverified; verify licensing before any source media is packaged.
- manual_review_required=YES flags source rows that must be semantically classified before assigning a visual-asset production brief.
- source_kind separates media from code, docs, configuration and structured data. Technical records are preserved as source references, not mislabelled as image/audio assets.

## Partitions

- reference.csv — 520 rows
- temporary-reference.csv — 1037 rows
- creator-hub-live-chl.csv — 1882 rows
- streambay-video-platform.csv — 11 rows

A twin ID is a stable planning key derived from source repository, path and Git blob identity. It is not proof of a completed deliverable. When an original asset is authored, add its actual editable source, runtime export, rights record, quality evidence and release state to ASSET_CATALOG.json; do not change a planned mapping to approved just because the source reference exists.
