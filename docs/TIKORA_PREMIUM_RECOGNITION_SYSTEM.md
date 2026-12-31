# TIKORA Premium Gifter Recognition & Ranking System

## Goal
Create TIKORA-owned gifter badges and ranking ribbons. Preserve the existing 50-level progression semantics and exact cumulative coin thresholds while replacing reference-derived artwork with original TIKORA designs.

## Visual identity
- Original faceted crest/shield geometry, machined metal rims, inset prism cores and individually varied level details.
- Physically based metal, enamel and gemstone materials with premium studio lighting.
- Ten easy-to-understand progression families, five levels each: Spark, Ember, Crest, Aegis, Luminary, Sovereign, Mythic, Eternal, Ascendant and Apex.
- Fifty unique badge names and stable level IDs.
- Ten original ranking ribbons with distinct folded geometry, medallions, metallic finishes and readable rank numbers.
- Profile, LIVE chat and ranking surfaces retain accessible text labels; colour alone never conveys rank.

## Data compatibility
\`catalog/recognition-system.json\` preserves the exact 50 cumulative gift-coin thresholds already present in TIKORA migration 012 and src/data.ts. This is an art/display upgrade only. Never change coin costs, gift ledger history, XP, badge ownership, ranking calculations, payouts or wallet balances as part of asset replacement.

## Authoring pipeline
\`\`\`bash
blender --background --factory-startup --python tooling/blender/build_recognition_assets.py
python3 tooling/validate_recognition_assets.py
\`\`\`

Output packages contain editable BLEND source, GLB runtime model, transparent PNG preview and SHA-256 manifest. Generated files remain prototypes until human review, rights review, accessibility, mobile performance and runtime integration evidence are recorded.

## Application integration contract
- Use the existing TIKORA Supabase project, profiles, wallet, gift ledger, ranking RPCs and Administrator Centre.
- Preserve all 50 levels, thresholds, earned badge history, opt-in/out state, admin revocations and audit trail.
- Preserve every existing gift coin price and financial operation.
- Profile: show current TIKORA gifter crest and a TIKORA rank ribbon/number only when a verified ranking record exists.
- LIVE chat: compact crest with accessible level label.
- Rankings: original ribbon and explicit No. N numbering.
- Keep server authority for gifter level, rank, gift price, event validity and wallet mutations. Never trust client-supplied totals.

## Gift catalogue boundary
The five original gift concepts already in the library (Abyssal Sovereign, Veloce Aether GT, Embermane Crown, Astral Meridian and Tempest Regent) remain separate. Each production gift needs a distinct TIKORA name and independently authored model, animation, sound, thumbnail and provenance. Existing coin prices must be mapped by stable gift ID after complete inventory; never guess or alter tiers. Third-party names, image URLs, animations and source files must not be shipped as TIKORA production assets.

## Legal and release status
These designs are intended to be independently authored and visually distinct. No design can guarantee freedom from every third-party claim; qualified IP review is required before commercial launch. Prototype generation does not mean production approval or app integration.
