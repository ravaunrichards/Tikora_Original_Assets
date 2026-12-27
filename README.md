# TIKORA Original Assets Library

**Status:** Foundation and production specification — original rendered/model/audio assets are not yet complete or approved.

This library is the canonical home for newly authored TIKORA-owned assets. It uses the exact TIKORA brand source and design language, and maps each source reference to a separately switchable TIKORA-original counterpart. Reference media is evidence for research only; it is never silently promoted into production.

## Asset principles

- Original TIKORA artwork, names, geometry, animation, sound and presentation.
- Premium photorealistic / physically based 3D where the asset benefits from 3D; clean vector and raster art where that is the correct format.
- Preserve the exact approved TIKORA logo and symbol from `TIKORA_SOCIAL_PLATFORM_BRAND_KIT`; do not redraw or modify them.
- Every asset has a stable kebab-case ID, provenance, rights status, variant relationship, quality status, dimensions, format, runtime budget and fallback.
- Keep original authoring sources separate from optimized runtime exports and previews.
- Never mark a placeholder, prompt, reference link or generated draft as a finished production asset.
- Third-party references remain source-linked and rights-restricted. No TikTok animation/video/audio/logo files are bundled as TIKORA production assets.
- Integrate through existing TIKORA accounts, Supabase, storage and application infrastructure. Do not create a parallel identity or asset database.

## Collection map

| Collection | Contents | Canonical owner |
|---|---|---|
| brand | Approved logo references, brand tokens, approved lockups | Brand kit |
| live-gifts | Gift objects, hero reveals, tiers, combo and battle effects | This library |
| live-effects | LIVE overlays, transitions, celebration, reactions, event FX | This library |\n| sound-effects | Original LIVE gift, UI, success and notification sound effects | This library; dedicated system/notification/ringtone repos remain canonical for those domains |
| profile-creator | Avatars, frames, profile decorations, creator identity accents | This library |
| badges-achievements | Verification, creator levels, ranks, achievements, fan badges | This library |
| social-reactions | Likes, comments, stickers, emoji-like original reactions | This library |
| live-ui-overlays | LIVE labels, goals, rankings, top-gifter, participant overlays | This library |
| gamewave | Gaming-mode objects, controller and game broadcast effects | GameWave asset family |
| meetwave | Meeting backgrounds, room effects and participant indicators | MeetWave asset family |
| academy | Learning, course, lesson and achievement visuals | Academy asset family |
| commerce-wallet | Coin, wallet, recharge and purchase UI artwork | TIKORA commerce |
| system-ui-icons | Shared 3D icons and interface states | Premium 3D icon library |
| themes | Theme-specific emblems, materials, scene objects | Tikora Themes |
| wallpapers | Device and in-app wallpaper art | Tikora Wallpaper |
| audio | Original system, notification, gift and ringtone sounds | Existing dedicated audio repositories |
| characters | Original character identities, poses, expressions and 3D models | TIKORA Characters |
| vehicles-worlds | Licensed/original vehicle and environment assets | Original asset pipeline; source models rights-reviewed |

Wallpaper, theme, system-sound, notification-sound, ringtone, icon and character repositories remain their domain sources of truth. This library indexes and links them rather than making uncontrolled duplicate copies. Newly authored product-specific sound effects are catalogued in `sound-effects` and must be reviewed before production.

## Asset lifecycle

`planned → concept → draft → review → approved → optimized → integrated`

Only `approved` and `integrated` assets may be selected for production. Variant selection is explicit and auditable. A missing or invalid variant falls back to the approved TIKORA original, never to an unlicensed reference file.

## Key documents

- `docs/ASSET_TAXONOMY.md`
- `docs/ART_DIRECTION_AND_QUALITY_STANDARD.md`
- `docs/VARIANT_SWITCHING_AND_PROVENANCE.md`
- `docs/TIKTOK_RESEARCH_AND_REFERENCE_BOUNDARIES.md`
- `catalog/ASSET_CATALOG.json`
- `catalog/REFERENCE_TWIN_MAP.json`

## Scope note

The current commit establishes the library architecture, verified source mapping and quality gates. It does **not** claim that all planned 3D models, animation clips, audio masters, textures or export packs have been produced.

## Repository validation and build

Run the catalogue and provenance checks:

```bash
python tooling/validate_library.py
```

Build and verify the five procedural gift prototypes (requires Blender):

```bash
blender --background --python tooling/blender/build_gift_assets.py
python3 tooling/validate_gift_build.py
```

Generate and validate the five original procedural sound-effect drafts (Python standard library only):\n\n```bash\npython3 tooling/audio/generate_original_sfx.py\npython3 tooling/audio/validate_original_sfx.py\n```\n\nThe GitHub Actions workflows run catalogue validation and can build the prototype package as a temporary workflow artifact. A passing workflow is not production approval. See `docs/BUILD_STATUS.md` and `docs/RELEASE_AND_CHANGE_CONTROL.md` for the current completion boundary and release gates.

## Standalone repository recovery

This standalone repository was seeded from the recovered asset-library foundation in `ravaunrichards/Tikora`. The main TIKORA repository remains the runtime integration source of truth; this repository owns the shared original-asset catalogue, production standards and authoring/build pipeline. Existing domain-specific asset repositories remain canonical for their own assets.


## Expanded reference coverage

- The 2026 public product-surface research is in docs/TIKTOK_SYSTEM_RESEARCH_2026.md.
- Repository ownership, source availability, SHA state and manifest discrepancies are recorded in docs/REFERENCE_REPOSITORY_INGESTION_AND_OWNERSHIP.md.
- catalog/FEATURE_ASSET_MATRIX.json maps 20 TikTok-like public product surfaces to planned original TIKORA asset families and formats.
- catalog/source-twin-registry/ preserves every row of the latest central reference routing manifest: 3,450 records across four source partitions. These are planning/provenance records, not finished deliverables.
- The source twin CI gate checks source Git hashes, unique IDs, rights state, variant policy, record totals and matrix completeness.

## Original asset source layout

All newly authored asset files belong under assets/ by collection. Keep editable Blender/design/audio sources separate from optimized exports and previews. Collection folders document their required file structure. Do not mirror source screenshots, TikTok artwork, audio, models or other third-party files into production collections without verified rights.

## Current verification boundary

The standalone repository's catalogue validator passed on 27 December 2026, and the latest available prototype build workflow also passed. Earlier prototype attempts failed before corrected successful runs. The expanded twin-registry validator is now part of CI and will be considered verified only after its new run completes. These CI results do not establish photorealistic asset quality, human visual/rights approval, full performance QA or TIKORA production integration.
