# TikTok Product-System Research for TIKORA Asset Planning

**Research snapshot:** 27 December 2026. Scope: publicly documented user-facing product surfaces, creator workflows and developer-facing publishing/display rules. This is not reverse engineering of private infrastructure, private APIs or recommendation algorithms. TikTok changes product availability by region, account type, age and release cohort; re-check official sources before any TIKORA release or external integration.

## Executive design rule

Use TikTok as the principal functional reference, not as a visual template to copy. TIKORA must independently author its product language, 3D silhouettes, character design, names, animation choreography, sound, typography and interaction layout. Do not extract or bundle TikTok logos, gift renders, source UI artwork, audio recordings, character designs or other protected expression without explicit rights.

## Public product-surface map

| Surface | Publicly documented behavior / research | TIKORA asset families and design outputs |
|---|---|---|
| Home feed and discovery | Personalized content discovery, category exploration and search are prominent product surfaces. Public help explains broad recommendation factors; it does not publish the internal ranking system. | Feed topic artwork, category emblems, content labels, creator cards, discovery empty states, search/filter icons and lightweight motion. |
| Short-form video and photo posts | Capture, upload, photo/video post creation, covers, editing, text, stickers, sound and effects are documented creator workflows. | Original cover templates, editable title treatments, transition packs, animated overlays, sticker packs, media status glyphs and creator presets. |
| Editing and Effects | TikTok Effect House supports authoring effects, virtual characters, games, sounds, stickers and interactive experiences. | Original AR/effect objects, 3D props, shader/material presets, face/scene overlays, interaction states and creator preview thumbnails. |
| Stickers and expressive comments | Official help documents DM sticker sets and custom/photo/video sticker use. 2026 newsroom updates also cover text, photo/video sticker comments, polls and voice comments. | Original static/animated sticker families, expressive reaction art, poll-state icons, voice-comment indicators, sticker pack covers and moderation states. |
| Profiles and creator identity | Creator/business accounts, public profile surfaces, profile imagery and creator tools are documented. | Avatar frames, creator badges, account-type emblems, profile background accents, verification states, achievement art and safe fallbacks. |
| Messaging and community | Direct messaging supports sticker sets and media-based expression; creator bulletin features are documented as profile-led community updates. | Original chat stickers, message reactions, bulletin cards, event/music cards, message-state icons and notification art. |
| LIVE broadcast | LIVE includes creator/video broadcast and viewer engagement, with gifts, likes, comments, follows, shares and other interaction notifications. | LIVE stage overlays, entry/host cards, viewer activity cues, top-supporter panels, chat badges, goals, notification stacks and compact mobile variants. |
| Gifts and virtual items | Viewers use Coins to activate Gifts; the in-app UI displays the required Coins for each Gift. Availability is region/account dependent. | Original gift thumbnails, asset models, effect sequences, sender/recipient labels, tier cues, catalogue art, fallback states and original sound design. |
| LIVE interactive gift effects | Effect House LIVE experiences include effects triggered by gifts; documented design groupings include visual, appreciation and performance/scene-enhancing effects. | Gift-triggered props, reactive scene elements, stage-lighting cues, celebration choreography, timed particle systems and creator-preview icons. |
| LIVE Match | Official help documents solo/team LIVE match behavior and scoring using engagement such as Gifts and likes. | Original team emblems, score widgets, countdown states, versus transitions, win/loss/neutral effects and accessible score indicators. Keep any TIKORA match power-up feature in TIKORA LIVE, not GameWave. |
| Fan Club | Official help documents missions/points, levels, member chat, special Gifts, badges, entrance spotlights and level celebrations. | Original fan emblems, rank progression tiles, member badges, entrance spotlights, level-up bursts and member-only state markers. |
| Co-host and multi-guest | TikTok documents co-hosting with multiple creators and multi-person LIVE formats. TIKORA keeps Co-Host and Multi-Guest as distinct product domains, following its own reference architecture. | Host stage compositions and role markers for Co-Host; guest invitation, roster, capacity, join/leave and publishing-permission visuals for Multi-Guest. Do not merge the two repositories. |
| LIVE Studio / desktop production | Public LIVE Studio help covers scene arrangement, comments/notifications, audio mixer, effects, device selection and stream metrics. | Scene frames, camera/source badges, audio-level/mute states, mixer controls, stream health, live notifications and responsive control surfaces. |
| Creator analytics | TikTok provides creator/business analytics and LIVE metrics. | Metric icons, chart motifs, trend labels, creator insights cards, empty/error states and date-range indicators. Do not imply that artwork determines analytics calculations. |
| Series and paid content | TikTok Series documents creator-led paid content collections and episodes. | Original series/course covers, episode cards, premium-access markers, progress rings, completion badges and unlock states. |
| Shop and commerce | TikTok Shop presents shoppable content and LIVE commerce where available. | Product cards, shoppable LIVE indicators, offer badges, cart/checkout status art and creator storefront accents. TIKORA payments remain its own approved merchant/payment architecture. |
| Coins, Gifts, Diamonds and profile frames | The Virtual Items Policy distinguishes virtual item types and recognition concepts. The policy applies by region and is not a TIKORA financial or payout specification. | TIKORA-owned coin/recharge icons, gift assets, creator recognition marks and profile frames. Set TIKORA economic rules independently; do not import TikTok values or payout assumptions. |
| Creative Center and trends | TikTok Creative Center publishes trend, creative and ad-insight surfaces; product features change over time. | Original trend/category symbols, creator campaign templates, insight visualizations and brand-safe campaign art. |
| Publishing and external display APIs | Content Posting API distinguishes Direct Post from Upload-to-Draft; user authorization, privacy selection, previews, consent and status tracking are required. Display API is a separate authorized content-display scope. | Consent/permission screens, privacy-state illustrations, preview frames, upload/post status icons and error/retry states. These are product UI assets, not credentials or APIs. |
| Safety, privacy and controls | Developer guidelines and platform policies require transparency, appropriate consent, user control and respect for intellectual property. | Report/block/privacy-state icons, age/eligibility cues, moderation review states, accessible warning/confirmation art and neutral empty states. |

## Official source register

All links below were consulted as public research references; feature descriptions above are paraphrased rather than copied.

- TikTok LIVE Gifts help: https://support.tiktok.com/en/live-gifts-wallet/gifts/gifts
- TikTok Virtual Items Policy (page states last updated 22 January 2026): https://t.tiktok.com/legal/page/row/virtual-items/en
- TikTok Intellectual Property Policy: https://t.tiktok.com/legal/page/global/copyright-policy/en?lang=en
- TikTok Effect House: https://effecthouse.tiktok.com/
- LIVE Interactive Gift Effects: https://effecthouse.tiktok.com/latest/live-interactive-gift-effect-challenge
- LIVE Match: https://support.tiktok.com/en/live-gifts-wallet/tiktok-live/live-match
- LIVE Fan Club: https://support.tiktok.com/en/live-gifts-wallet/tiktok-live/live-fan-club
- LIVE Studio help: https://www.tiktok.com/live/studio/help/article/Get-started-with-your-first-LIVE/Learn-the-basics-of-LIVE
- TikTok Editing, Posting and Deleting: https://support.tiktok.com/en/using-tiktok/creating-videos/editing-posting-and-deleting
- TikTok Stickers: https://support.tiktok.com/en/using-tiktok/messaging-and-notifications/tiktok-stickers
- Creator/business account: https://support.tiktok.com/en/using-tiktok/growing-your-audience/switching-to-a-creator-or-business-account
- TikTok Series: https://support.tiktok.com/en/business-and-creator/tiktok-series/create-and-manage-series
- Content recommendations: https://support.tiktok.com/en/using-tiktok/exploring-videos/how-tiktok-recommends-content
- Content Posting API: https://developers.tiktok.com/doc/content-posting-api-get-started
- Display API: https://developers.tiktok.com/doc/display-api-overview
- Content Sharing Guidelines: https://developers.tiktok.com/doc/content-sharing-guidelines
- Developer Guidelines: https://developers.tiktok.com/doc/our-guidelines
- Creative Center: https://ads.tiktok.com/business/creativecenter/
- TikTok Newsroom (voice comments, polls and sticker comments update, 3 September 2026): https://newsroom.tiktok.com/

## Region, date and evidence limitations

- TikTok policy, feature access, gifts and virtual item inventories can differ by region, account, age and session. A public catalogue or third-party gift site is not a region-independent official API.
- TIKORA's 1,687-entry gift index is a third-party snapshot captured 14 December 2026. Do not use it as an authoritative live price feed or claim it is the current Jamaica catalogue.
- Do not infer exact private algorithms, undocumented APIs, source file names, feature rollout status or internal service architecture from public product behavior.
- This is a product-surface inventory for asset planning, not a claim that every TikTok surface is enabled for every user or country.
- Official developer APIs require their own product integration, app review and user authorization. Do not create or simulate permissions using asset files.
- TIKORA's gifts, wallet economics, creator benefits, payment processing, moderation and account rules must be independently designed and reviewed.

## Asset production requirements

Every original asset family must have a design brief; stable asset ID; exact TIKORA brand-token reference; original editable source; optimized platform exports; preview; variant mapping; rights/provenance record; technical metadata; visual approval; accessibility/reduced-motion treatment; mobile/desktop performance evidence; and integration/fallback evidence. A reference URL, prompt, catalog row or successful CI run is not a finished asset.