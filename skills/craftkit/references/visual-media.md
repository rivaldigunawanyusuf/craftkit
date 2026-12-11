# Art Direction, Product Visuals & Code Treatments

Pair quiet application chrome with deliberate, authentic visual moments rooted in the product domain rather than generic abstract decoration.

## 1. Visual Necessity & Hierarchy

- **Dashboards and workspace tools**: Rarely need ornamental artwork. Visual richness comes from well-proportioned charts, tabular precision, live operational states, user photos, or coded representations of real domain objects (such as a payment slip, invoice preview, schedule slot, or digital pass). Limit generated assets here strictly to empty states, onboarding guides, or explicit user requests.
- **Public landing heroes and empty states**: Benefit from one focused scene or concrete product demonstration showing the actual artifact promised by the headline. Avoid scattering decorative illustrations beside every secondary feature card.

## 2. Scene Heroes & Coded Product Previews

- **Full-bleed scene hero**: Place a single cohesive image across the hero stage with the visual subject positioned off-center so calm open background space frames the headline, subhead, and primary CTA without visual noise. Pair it with a coded product preview emerging cleanly from the lower edge when reinforcing software capabilities.
- **Asymmetric split hero**: Give the visual stage at least half of desktop width while aligning editorial copy optically against the media height so neither column leaves hollow vertical corners.
- **Coded UI previews**: Build realistic component previews using the screen's live token system and plausible domain data (concrete client names, realistic invoice IDs such as `INV-0418`, consistent totals across surrounding lists and embedded device mockups) instead of generic `[X]` placeholders or arbitrary repeating numbers.

## 3. Art Direction Styles & Common Pitfalls

Select one visual direction matching the product character and apply it consistently:

| Product Character | Suitable Direction | Composition Focus |
| :--- | :--- | :--- |
| Technical, data, infrastructure | Optics on dark surface or crisp isometric schema | Clean light geometry on deep canvas backdrop |
| Approachable B2B SaaS, fintech, operations | Flat editorial vector illustration | Crisp geometric characters or workflow objects in brand palette on clean tinted backdrop, zero baked text |
| Editorial, heritage, publishing | Editorial photography or monochrome print/engraving | Matched paper/ink palette across type and art |
| Warm, consumer, craft | Painted natural environment or tactile soft 3D | Calm sky/table area open for typography |
| Commerce, hardware, finance | Studio-lit physical object render | Single isolated object with soft contact shadow |

**Avoid**:
- Prompt-requested artificial film grain or mottled paper textures (generative models often bake grid/checker artifacts into pixels; add subtle CSS noise only if genuinely needed).
- Generic glowing nebulae, iridescent liquid chrome, floating wireframe shapes, glowing circuit brains, or stock robots unless the product literally depicts them.
- Multi-subject collages that dilute focus at a glance.
- Text, buttons, or synthetic logos baked inside raster imagery instead of rendered as crisp HTML text.

## 4. Consent-Gated Generation & Prompt Structure

Before calling any paid or external image generation tool, present the prompt, target model, and output dimensions and ask confirmation once. Store finalized assets locally inside project static directories (WebP, AVIF, or clean `@2x` PNGs with descriptive `alt` text) rather than temporary expiring links.

- **Credential & QA discipline**: Read image generation API keys solely from environment variables (never hardcode keys in scripts or design specs). Visually inspect every generated file via an image reader immediately after download, regenerate any output containing garbled text, watermarks, or geometry glitches, and retry transient `5xx` errors per single failed asset instead of regenerating already-verified files. Pair multi-role RBAC cards or team collaboration strips with consistent portrait avatars rather than empty placeholder circles.

If no generation tool is connected and custom hero artwork is requested, reserve an empty sized slot matching the surface ramp and container radius (no placeholder text or broken box labels) and provide the ready-to-run prompt, recommended tool type, and target filename in your final notes.

Structure generation prompts in this exact order:
1. **Concrete single subject**: Describe the physical artifact or scene in one clear sentence.
2. **Simple environment**: Ground it without cluttered background objects.
3. **Light and page palette**: Specify light direction and match backdrop edge tone to the canvas hex.
4. **Cohesive style**: State one medium (`studio product photo`, `matte 3D render`, `painted landscape`).
5. **Negative-space framing**: Define subject offset and open space reserved for overlays (including calm lower zone on 16:9+ hero scenes).
6. **Exclusions**: Explicitly forbid text, typography, watermarks, logos, and UI frames.
7. **Format**: Specify `2x` target pixel dimensions matching the slot aspect ratio.

## 5. Surface Blending & Device Overlays

- **Seamless edges**: Match background hues directly on isolated assets or soften outer boundaries with CSS masking (`mask-image: radial-gradient(closest-side, #000 72%, transparent)`) or subtle canvas-matched edge gradients so rectangular photos never clash as harsh cutouts.
- **Cutout legibility on dark surfaces**: When placing dark-screened devices onto matching backdrops, keep screen interiors subtly distinct from background ink before alpha extraction or wrap clean HTML inside straight-on screen coordinates transformed alongside the frame so UI typography stays razor sharp.

## 6. Lightweight Code Image Treatments

Use code-based pixel treatments sparingly on a primary focal image only when they unify photography with the surface palette:

- **CSS / SVG Duotone**: Map luminance to the palette's darkest ink and accent color using a grayscale image layer under a tinted `mix-blend-mode: color` overlay or an inline SVG `feColorMatrix`.
- **Single-pass halftone or ordered dither**: Compute brightness-scaled dots (`light * cell / 2` radius) or 2- to 3-color ordered dithering once upon image load (never recalculate per animation frame).
- **Animated glyph or dot grids (strict GPU limits)**:
  - Pre-bake glyph atlases and read source pixel data once on load; never call `getImageData()` inside `requestAnimationFrame`.
  - Cap canvas DPR at `2` and throttle subtle idle flicker to `8` to `12` steps per second, updating only a small fraction of visible cells.
  - Pause the animation loop whenever the canvas leaves the viewport via `IntersectionObserver` and render a static frame under `@media (prefers-reduced-motion: reduce)`.
