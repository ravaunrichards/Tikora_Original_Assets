# TIKORA Integration Contract

- Main TIKORA remains the production source of truth.
- This library supplies stable asset IDs, metadata and approved runtime paths; it does not introduce a new identity provider, wallet, gift ledger, storage project or payment system.
- Use existing TIKORA authenticated sessions, Supabase project, private media storage and server-side authorization.
- LIVE gift animation events may be emitted only after the existing server-side gift transaction is verified and committed. Client-supplied fake gift events must never trigger premium gift assets.
- Keep sender, recipient, room, transaction and event IDs attached to the animation event; enforce idempotency and deterministic ordering.
- Asset failures must degrade to a lightweight approved fallback and must never interrupt LIVE video/audio.
- Support queueing, priority, combo aggregation, concurrent senders, mute, reduced motion, low-memory mode and mobile data constraints.
- Preserve all existing gift pricing, wallet balance, payment configuration, ledger, and security controls.
- Admin asset uploads require authorization, MIME/type validation, malware scanning, provenance, license review, versioning and audit history.
- Theme, wallpaper, audio, character and icon domains keep their established source-of-truth repositories. This library may index their approved asset IDs but must not create duplicate catalogs.


## Repository boundary and canonical ownership

- Canonical standalone asset repository: https://github.com/ravaunrichards/Tikora_Original_Assets.
- TIKORA app source of truth and runtime integration target: https://github.com/ravaunrichards/Tikora.
- This asset repository owns independently authored shared original source files, optimized exports, previews, asset metadata, variant mappings and build/release tooling.
- It does not own or replace TIKORA authentication, storage authorization, payments, wallet, gift transactions, LIVE room state or production deployment.
- The brand kit, 3D icon library, character registry, themes, wallpapers, ringtones, system sounds and notification sounds remain canonical owners of their respective domains. Link by stable owner and asset ID; avoid duplicate media copies.

## Variant behavior

- Default requested variant is tikora-original.
- Reference mappings are for research and provenance only. All current source twin entries are planned and runtime_selectable=false.
- A reference variant may become selectable only after explicit rights clearance, asset review, secure storage, allowlisted source, compatibility testing and TIKORA Admin Centre approval.
- Runtime selection must be server-controlled and versioned. The client may request a permitted presentation preference but must not bypass rights/approval or directly load arbitrary reference URLs.
- If an original asset is unavailable, use an approved TIKORA fallback. Do not automatically fall back to an unlicensed reference asset.

## Release lifecycle

Only an asset with approved rights/provenance, visual and technical sign-off, an optimized delivery package, accessibility treatment, target-device performance evidence, a stable checksum, release version and integration tests may be marked approved/optimized/integrated. The current five gift files are procedural prototypes and remain excluded from production selection.


## Original sound-effect integration

- Product-specific sound effects in the `sound-effects` collection are separate from the canonical system sounds, notification sounds and ringtones maintained in their dedicated repositories.
- Current procedural WAVs are draft source masters only. Do not wire them into production playback until audio mastering, loudness/true-peak targets, loop/cut behavior, mobile codec exports, accessibility and device QA are approved.
- Playback must respect the user's global sound setting, per-category controls, device mute state where applicable, reduced-stimulation preferences and LIVE host/viewer mute controls.
- Avoid overlapping repeated cues: debounce, coalesce, priority-limit and rate-limit notifications and gift effects. Provide a silent fallback and never block video, microphone, room state or payment processing on audio decode/playback.
- Sound is presentation only. A sound cue must never be treated as evidence that a gift, purchase, wallet credit or other financial transaction succeeded. Only the existing server-verified transaction/ledger event can authorize the associated premium gift animation.
- Keep WAV source masters and their hashes/provenance in this repository. Generate runtime codecs and target-specific variants only through a deterministic, documented build step with quality checks and retained source hashes.
