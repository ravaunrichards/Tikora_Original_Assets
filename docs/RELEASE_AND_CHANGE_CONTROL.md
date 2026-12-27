# Release and Change Control

## Asset identity

- Use stable lowercase kebab-case asset IDs.
- Keep the original editable source and each runtime export traceable to the same asset ID and revision.
- Never overwrite an approved asset in place. Publish a new immutable version and update the catalogue after review.
- Keep collection ownership clear. Themes, wallpapers, icons, characters and audio remain governed by their dedicated TIKORA repositories; link rather than duplicate their source-of-truth files.

## Required release record

Every release candidate must include:
- Asset ID, display name, collection, revision and selected variant.
- Authoring source, generator/tool version, source repository and source commit.
- Rights/provenance status and any applicable license or written permission.
- Runtime paths, format, codec, dimensions, duration, frame rate and file size as relevant.
- SHA-256 checksums for source and delivery files.
- Preview images and visual review evidence.
- Automated validation, visual sign-off, accessibility and reduced-motion review.
- Performance results for target Android, iOS and desktop/browser classes.
- Fallback behavior and the TIKORA feature that consumes the asset.
- Approver, approval date and release notes.

## Approval boundaries

- `planned`, `concept`, `draft` and `review` are non-production states.
- `approved` means creative, rights, accessibility and technical reviews have passed.
- `optimized` means delivery exports and device budgets have been verified.
- `integrated` means the asset has been verified in its intended TIKORA feature.
- A GitHub Actions pass proves only the checks executed by that workflow. It is not a substitute for human visual, rights, accessibility or integration approval.

## References and third-party materials

External screenshots, videos, models, names and animations are research evidence only unless the repository records sufficient rights to use them. Similar high-level interaction patterns may inspire an independently authored TIKORA implementation, but source expression, logos, branded designs, ripped models and sound recordings must not be copied into production without permission.

## TIKORA integration safety

- Use the existing TIKORA authenticated session, Supabase project, private media storage and server-side authorization.
- Do not create another identity provider, wallet, payment system, gift ledger or storage project.
- Trigger LIVE gift playback only from a verified, committed server-side gift transaction.
- Preserve sender, recipient, room, transaction and event IDs; apply idempotency and deterministic ordering.
- Asset failure must fall back to an approved lightweight asset and must never interrupt LIVE video/audio.
