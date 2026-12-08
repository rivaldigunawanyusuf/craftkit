# Right-to-Left Layouts & Multilingual Craft

Treat right-to-left (`rtl`) interfaces (Arabic, Persian, Urdu, Hebrew) as complete directional mirrors rather than left-to-right pages with translated strings. Apply these rules alongside base contrast and responsive standards whenever `dir="rtl"` or bilingual mixed scripts are present.

## 1. Root Direction & CSS Logical Properties

- Set both `lang` and `dir="rtl"` on `<html>` (for example `<html lang="ar" dir="rtl">`) so native punctuation alignment, scrollbars, and font fallback behave properly.
- Write CSS and utility classes exclusively with flow-relative logical properties so layouts flip cleanly without overrides:
  - CSS: `margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `text-align: start`, `border-start-start-radius`.
  - Utilities: `ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `rounded-s-*`.
  - Avoid physical directional styles (`ml-*`, `mr-*`, `left-*`, `right-*`, `text-left`) in bilingual components.
- Never mirror container wrappers with `transform: scaleX(-1)`, which renders child text backward.

## 2. Layout Mirroring & Selective Icon Rules

- Mirror entire shell orientation in RTL: navigation sidebars move right (`inline-start`), brand identity anchors at top right, primary buttons lead action pairs from the right, and steppers, sliders, and progress bars fill right to left.
- **Mirror directional and sequence icons only**: back/forward arrows, breadcrumb chevrons, next/previous pagination arrows, reply/send icons, list indent markers, undo/redo arrows, and sidebar toggles (`[dir="rtl"] .icon-directional { transform: scaleX(-1); }`).
- **Keep physical and universal symbols unflipped**: media play/pause controls, clocks, checkmarks, search magnifying glasses, telephones, downward download icons, logos, and icons containing Latin letters.

## 3. Bidirectional Text (`Bidi`) Isolation

- Wrap embedded Latin product names, semantic versions (`v1.3.0`), inline code snippets, and URLs inside `<bdi>` or apply `unicode-bidi: isolate;` so weak punctuation never jumps across directional runs.
- Wrap signed numeric deltas (such as `+12%` or `-4`) inside `<bdi dir="ltr">` so minus and plus signs stay attached to their digits instead of flipping to `12%+`.
- Apply `dir="auto"` to inline `<bdi>` spans wrapping user-entered names or queries rather than on whole table cells or flex blocks, preventing single rows from breaking grid column alignment.
- Keep dedicated inputs for email, URL, telephone numbers, and access codes as `dir="ltr"` with `text-align: end` so typing behaves naturally while aligned neatly with neighboring fields.

## 4. Numeral Systems & Tabular Alignment

- Pick one numeral system consistently per screen and never mix digits inside the same view: Western (`0-9`), Eastern Arabic-Indic, or Persian numerals.
- Format numbers and dates through `Intl.NumberFormat` (for example `new Intl.NumberFormat('ar-EG')` or `{ numberingSystem: 'latn' }`) instead of manual string concatenation.
- Apply `font-variant-numeric: tabular-nums` and `text-align: end` (`inline-end`, placing decimals and column edges aligned to the left in RTL).

## 5. Script-Native Typography

- Load multi-weight typefaces engineered for the target script paired with matching Latin companions rather than relying on arbitrary system fallbacks:

| Product Tone | Arabic / Script Family | Latin Companion | Mono / Display Partner |
| :--- | :--- | :--- | :--- |
| Technical, crisp, structured | `IBM Plex Sans Arabic` | `IBM Plex Sans` | `IBM Plex Mono` |
| Neutral, clean, multi-purpose | `Noto Sans Arabic` | `Noto Sans` | `Noto Kufi Arabic` (display) |
| Warm, modern interface | `Readex Pro` | `Readex Pro` | `Reem Kufi` (hero display) |
| Persian primary | `Vazirmatn` | `Vazirmatn` | Matches UI family |
| Editorial, literary | `Noto Naskh Arabic` / `Amiri` | Matching `Noto Sans` / serif | Dedicated reading face |

- For Hebrew interfaces use `Noto Sans Hebrew`, `Heebo`, or `Rubik`; for Urdu reading copy use `Noto Nastaliq Urdu`.
- **Zero letter spacing**: Keep `letter-spacing: 0` across connected cursive scripts at every heading and body size. Non-zero tracking disconnects ligatures and breaks word shapes.
- **No synthetic italics or casing rules**: Connected scripts do not support oblique italics cleanly and have no uppercase/lowercase distinction; derive emphasis purely from weight (`400`/`500`/`600`), size, and ink contrast.
- **Generous vertical metrics**: Keep Arabic body text at `15px` to `17px` (`>= 13px` captions), body `line-height` between `1.6` and `1.8`, and heading `line-height` between `1.3` and `1.4` so vowel marks and dots never clip.
- **Natural alignment**: Left-start-align (`text-align: start`) short interface lines rather than forcing justification or inserting synthetic `tatweel` character elongation.

## 6. Locale Punctuation & Quoted Text Integrity

- Use native script punctuation cleanly without leading spaces: Arabic comma (`،`), semicolon (`؛`), and question mark (`؟`), paired with concise local copy free of exclamation marks or inflated slogans.
- Preserve authoritative quoted, literary, poetic, or sacred passages verbatim with exact diacritics from verified sources rather than paraphrasing or truncating mid-phrase. Present sacred or classical excerpts in a dedicated reading typeface on calm paper surfaces with zero gradient text, glows, or ambient animation.
