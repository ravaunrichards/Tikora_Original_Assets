# Reference Repository Ingestion and Ownership Register

**Audit snapshot:** 27 December 2026. This is a manifest-level inventory and source-ownership record, not a claim that every binary file has been visually inspected, rights-cleared or copied into this standalone repository.

## Dedicated repository ownership

This repository owns the shared TIKORA-original asset taxonomy, art direction, original asset source files and exports genuinely authored for TIKORA, their asset catalogue, provenance, twin registry, authoring pipeline and release validation.

The production app at https://github.com/ravaunrichards/Tikora remains the runtime integration source of truth. Do not move its application code, credentials, database, wallet, LIVE gift ledger or production environment into this repository. The exact TIKORA logo is owned by the brand kit and must be consumed from its approved source, not redrawn.

## Source repositories checked

| Repository | Canonical purpose | Handling in this library |
|---|---|---|
| [Tikora](https://github.com/ravaunrichards/Tikora) | Production application, asset registry/catalogue, LIVE gifting security and runtime | Integrate through existing APIs, auth, Supabase and storage. No parallel wallet or ledger. |
| [Tikora-References](https://github.com/ravaunrichards/Tikora-References) | Master reference index, source pins, manifests, hashes and audits | Master provenance/routing index; preserve source commit and SHA. |
| [Tikora-Live-Streaming-References](https://github.com/ravaunrichards/Tikora-Live-Streaming-References) | LIVE/broadcast/stream source collection | LIVE stage, studio, overlays, notification and stream-state research. |
| [Tikora-Multi-Guest-References](https://github.com/ravaunrichards/Tikora-Multi-Guest-References) | Guest invitations, layouts, participant states and permissions | Keep distinct from Co-Host. |
| [Tikora-CoHost-References](https://github.com/ravaunrichards/Tikora-CoHost-References) | Multi-host compositions, host roles and host-vs-host formats | Keep distinct from Multi-Guest. |
| [Tikora-Messaging-References](https://github.com/ravaunrichards/Tikora-Messaging-References) | Messaging and calling | Sticker, reaction, call-state and message visual research. |
| [Tikora-Authentication-References](https://github.com/ravaunrichards/Tikora-Authentication-References) | Authentication and identity references | UI research only; runtime identity remains TIKORA's existing auth. |
| [Tikora-Database-References](https://github.com/ravaunrichards/Tikora-Database-References) | Data model/schema material | Technical evidence, not a visual asset collection. No schema migration by this asset library. |
| [Tikora-API-References](https://github.com/ravaunrichards/Tikora-API-References) | API/integration references | Technical evidence; do not copy secrets or treat examples as deployable endpoints. |
| [Tikora-Security-References](https://github.com/ravaunrichards/Tikora-Security-References) | Privacy/security reference material | Design and review evidence; do not change production controls. |
| [Tikora-UI-UX-References](https://github.com/ravaunrichards/Tikora-UI-UX-References) | UI/UX and visual evidence | Reference-only; rights/provenance still applies. |
| [Tikora-Infrastructure-References](https://github.com/ravaunrichards/Tikora-Infrastructure-References) | Infrastructure and DevOps evidence | Technical documentation, not product artwork. |
| [TIKORA_SOCIAL_PLATFORM_BRAND_KIT](https://github.com/ravaunrichards/TIKORA_SOCIAL_PLATFORM_BRAND_KIT) | Approved exact wordmark and symbol; platform directory | Reuse exact approved logo files. Never redraw. |
| [TIKORA-SOCIAL-MEDIA-PROFILE-REFERENCES](https://github.com/ravaunrichards/TIKORA-SOCIAL-MEDIA-PROFILE-REFERENCES) | Profile layout evidence and platform index | Compare high-level patterns; no unlicensed platform marks. |
| [Premium-3D-icon-library](https://github.com/ravaunrichards/Premium-3D-icon-library) | Canonical 3D icon renderer and catalogue | Preserve original TIKORA renderer; extend through its owning repo. |
| [Tikora_Themes](https://github.com/ravaunrichards/Tikora_Themes) | Themes, PBR materials, scenes, motion presets | Themes repo remains owner; reference its asset IDs. |
| [Tikora_Wallpaper](https://github.com/ravaunrichards/Tikora_Wallpaper) | Wallpapers | Wallpaper repo remains owner; do not duplicate binaries here. |
| [Tikora_System_Sound](https://github.com/ravaunrichards/Tikora_System_Sound) | System sounds | System sound repo remains owner; inspect actual audio files before release claims. |
| [Tikora_Notification_Sound](https://github.com/ravaunrichards/Tikora_Notification_Sound) | Notification sounds | Notification sound repo remains owner; inspect actual audio files before release claims. |
| [Tikora_Ringtones](https://github.com/ravaunrichards/Tikora_Ringtones) | Ringtones and generator | Preserve ten original WAVs in canonical owner repo; link, do not duplicate. |
| [Tikora-Characters-](https://github.com/ravaunrichards/Tikora-Characters-) | Shared character registry/studio architecture | Characters repo owns identities and registry; use consent/license rules. |
| [Tikora_Cars](https://github.com/ravaunrichards/Tikora_Cars) | Vehicle/game-related source media | Rights and format unverified; do not import into commercial assets until cleared. |
| Temporary gift MP4 source (historical name in twin map) | Five user-supplied visual motion examples | Current GitHub path was unavailable during this audit. Keep path/provenance records reference-only; do not invent replacement files. |

## Current manifest reconciliation

The central reference repository has two related records that currently disagree by two rows:
- The master index/audit documentation describes 3,448 audited file paths.
- The live CATEGORY-ROUTING-MANIFEST.csv fetched on 27 December 2026 contains 3450 data rows after its header.
- The live REFERENCE-FILE-INDEX.csv contains 3448 data rows after its header.

The live routing manifest is used to build the twin registry in this repository. The mismatch is left open for reconciliation against the central master commit; no records were deleted or silently adjusted.

### Current routing manifest

| Source repository | Rows |
|---|---:|
| Reference | 520 |
| Temporary-Reference | 1,037 |
| Creator-Hub-Live-CHL | 1,882 |
| streambay-video-platform | 11 |
| **Total** | **3450** |

| Migration status | Rows |
|---|---:|
| AVAILABLE_VIA_PINNED_SOURCE | 2,279 |
| COPIED_SHA_VERIFIED | 1,017 |
| MIGRATED_SHA_MATCH | 154 |
| **Total** | **3450** |

- 1,800 rows are marked manual_review=NO; 1,650 are marked manual_review=YES.
- Source paths include visual media, code, manifests, documents and configuration. The twin registry classifies types so technical records are not mislabelled as production artwork.
- Every registry row is planned, defaults to tikora-original and is not runtime-selectable. A twin ID is a stable planning/provenance key, not a delivered model or image.

## Existing dedicated original asset sources

- Premium 3D icons: the original TIKORA renderer is in Tikora/src/TikoraIcon3D.tsx, with canonical graphite/black and champagne-gold treatment. Its catalogue reports 350 registered entries, 44 integrated and 256 planned; planned icons are not completed assets.
- Themes: existing theme system includes PBR materials, a GLTF prism model, theme vectors and motion/material metadata; its own README states more 3D detail, preview renders and host integration remain in progress.
- Ringtones: ten original WAVs and generator/validator.
- System sounds and notification sounds: repositories exist, but check each catalogue and actual binary presence before stating all sounds are complete.
- Characters: shared registry repository defines canonical identity, ownership, licensing, consent and access principles.
- Wallpaper, theme, sound, ringtone, icons and character libraries remain single-owner source repositories. This library links them rather than maintaining unmanaged copies.

## Gift reference mapping

TIKORA's historical reference gift index has 1,687 unique reference IDs and 1,687 planned TIKORA asset IDs, from a 14 December 2026 third-party snapshot. It is metadata-only and is not proof of 1,687 original gift assets. The five example MP4 paths in the existing twin map associate high-level concepts (whale, fictional sports car, lion, cosmic gateway and storm sovereign) with five independent TIKORA creative briefs. The source MP4 repository returned 404 in this audit; paths are preserved but media bytes have not been revalidated.

## Rights and preservation rules

1. Preserve source paths, pinned commit IDs, Git blob SHAs and destination routing.
2. Do not copy third-party media into the TIKORA production library without verified license/permission.
3. Do not rewrite source history or delete duplicate candidates as a side effect of asset creation.
4. Keep source-only or unavailable references marked as such; never infer missing bytes.
5. Do not promote a mapped/planned twin to approved without original source, delivery exports, rights evidence, preview, technical validation, quality and accessibility review, performance evidence and TIKORA integration verification.
6. Do not create another account provider, asset database, storage project, payment service or gift ledger.