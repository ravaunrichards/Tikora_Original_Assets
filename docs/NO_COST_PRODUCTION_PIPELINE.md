# No-Cost TIKORA Asset Production Pipeline

## Cost rule

This repository uses a no-paid-service production path. Do not call paid 3D generation, sound generation, texture, render-farm or asset-marketplace services. Do not create subscriptions, incur usage charges, or consume paid credits. A future paid service requires an explicit user decision outside this workflow.

## Free production toolchain

- **Blender:** primary editable modeling, sculpting, UV, PBR shading, animation, camera, lighting, rendering and GLB export tool. Blender is free and open source; its built-in Cycles renderer supports path-traced rendering. See https://www.blender.org/. 
- **Poly Haven:** optional CC0 HDRIs, photoscanned PBR textures and supporting 3D props. No paywall or account is required for its CC0 assets. See https://polyhaven.com/ and https://polyhaven.com/about-contact.
- **ambientCG:** optional CC0 PBR surfaces, HDRIs and models. Its asset pages state CC0 use, including commercial use. See https://ambientcg.com/.
- **Python standard library:** deterministic procedural geometry/build manifests, audio synthesis and checksum/format validation where a handcrafted source pipeline is appropriate.
- **GitHub Actions:** automated Blender builds and QA on the existing repository; no external paid generation service is required. Hosted runner availability and usage remain subject to GitHub account limits.

## Asset originality and provenance

CC0 textures and HDRIs may be used as supporting material inputs, but the actual TIKORA design, silhouette, composition, naming, animation, UI and sound identity must be authored for TIKORA. Do not copy recognizable third-party gift designs, branded props, characters, logos, UI, sounds or animations. Preserve each external source's asset ID, exact URL, retrieval date, license, file hash and modifications in a per-asset provenance record before committing downloaded media. Do not rely on a website-wide license statement when a specific asset has a different license or embedded third-party marks.

## Quality pipeline

1. Approve a unique TIKORA creative brief and distinct silhouette.
2. Model in Blender with clean topology, bevels, normals, UVs and efficient polygon budgets.
3. Apply physically based materials using authored shaders and optional verified CC0 texture maps.
4. Light with a real studio HDRI plus controlled key, fill and rim lights.
5. Create production camera framing and high-quality render previews.
6. Export editable .blend source, GLB, PNG preview and JSON manifest with SHA-256 hashes.
7. Validate GLB structure, dimensions, textures, missing files, checksums and mobile budgets.
8. Create animation, audio, accessibility and device-specific QA separately; a still 3D model is not a completed LIVE effect.
9. Keep lifecycle state at draft until human art review, rights review, accessibility, performance and TIKORA integration are evidenced.

## Honest scope boundary

Procedural models are useful as editable blockouts and first prototypes, but cannot automatically be described as photorealistic finished hero assets. Use human-readable review gates for anatomy, product design, sculpting, material realism, animation staging, audio mix and device performance. A free toolchain removes service charges; it does not remove the expert art and QA work required for premium quality.

## Paid generator availability

The previously tested connected sound-generation option reported zero credits and quoted three credits for a five-second sound. It is excluded from this pipeline. No credits were spent. Generate original audio locally with the Python standard library/Blender or leave the sound package explicitly blocked until a no-cost verified path is ready.
