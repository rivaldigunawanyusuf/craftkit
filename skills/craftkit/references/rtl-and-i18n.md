# Right-to-Left, Bidirectional & CJK Multilingual Craft

Treat right-to-left (`rtl`) interfaces (Arabic, Persian, Urdu, Hebrew) as complete directional mirrors, and apply script-native typography and line-breaking rules for RTL and CJK (`ko`, `ja`, `zh`) screens rather than swapping strings inside a Latin layout. Apply these rules alongside base contrast and responsive standards whenever `dir="rtl"`, mixed bidirectional text, or non-Latin scripts appear.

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

- For Hebrew interfaces use `Noto Sans Hebrew` (with `Noto Sans` / `Noto Sans Mono`), `Rubik`, or `Frank Ruhl Libre` (editorial); for Urdu reading copy use `Noto Nastaliq Urdu`.
- **Zero letter spacing**: Keep `letter-spacing: 0` across connected cursive scripts and Hebrew interface text at every heading and body size. Non-zero tracking disconnects Arabic/Persian/Urdu ligatures and adds noise in Hebrew.
- **No synthetic italics or casing rules**: Non-Latin scripts here do not support oblique italics cleanly and have no uppercase/lowercase distinction; derive emphasis purely from weight (`400`/`500`/`600`), size, and ink contrast.
- **Generous vertical metrics**: Keep Arabic body text at `15px` to `17px` (`>= 13px` captions), body `line-height` between `1.6` and `1.8`, and heading `line-height` between `1.3` and `1.4` so vowel marks and dots never clip. For Hebrew, give descender-heavy headlines (`ק ך ן ף ץ`) `1.15` to `1.25` `line-height` and body text `1.5` to `1.6` (`1.7` to `1.9` when `nikud` vowel points are present).
- **Natural alignment**: Left-start-align (`text-align: start`) short interface lines rather than forcing justification or inserting synthetic `tatweel` character elongation.

## 6. Locale Punctuation & Quoted Text Integrity

- Use native script punctuation cleanly without leading spaces: Arabic comma (`،`), semicolon (`؛`), and question mark (`؟`), paired with concise local copy free of exclamation marks or inflated slogans.
- For Hebrew interface copy, attach single-letter prefixes before Latin words or digits with a hyphen (`ב-2026`, `ה-API`, never spaced or glued), use geresh/gershayim (`׳`/`״`) for acronyms without letting smart-quote conversion corrupt them, use consistent straight or typographic quotes, keep maqaf (`־`) for literary prose, format currency/dates with `Intl` (`he-IL`), and prefer gender-neutral noun or infinitive labels (`הרשמה`, `שמירה`) over awkward slash forms.
- Preserve authoritative quoted, literary, poetic, or sacred passages verbatim with exact diacritics from verified sources rather than paraphrasing or truncating mid-phrase. Present sacred or classical excerpts in a dedicated reading typeface on calm paper surfaces with zero gradient text, glows, or ambient animation.

## 7. CJK Typography, Line Breaking & Copy (`ko`, `ja`, `zh`)

- **Explicit `lang` and real web fonts**: Set `<html lang="ko">`, `ja`, `zh-Hans`, or `zh-Hant` so browsers pick the correct Han glyph variants and line-break rules. Load multi-weight fonts built for the target script (`Pretendard`, `Noto Sans KR`, or `IBM Plex Sans KR` for Korean; `Noto Sans JP` or `Zen Kaku Gothic New` for Japanese; `Noto Sans SC` or `Noto Sans TC` for Chinese) and verify the font loads rather than silently falling back to mismatched system glyphs.
- **Weight and metric overrides**: Because dense CJK strokes blur together at `500` over `400`, headings at `600` to `700` are standard (overriding the Latin `400`/`500` cap; limit to three weights such as `400`, `500`, `700`). Never use synthetic italics; use weight or color instead. Keep body `line-height` at `1.5` to `1.7` and `letter-spacing: 0` on body/small text (`-0.01em` to `-0.02em` on large display headings only).
- **Script-aware line breaking**: For Korean, set `word-break: keep-all; overflow-wrap: anywhere;` so words stay intact while long URLs or numbers still wrap. For Japanese and Chinese, set `line-break: strict;` so small kana and closing punctuation never start a line. Apply `text-wrap: balance;` on short headings so orphan characters do not strand on the final line.
- **Copy and punctuation**: Sentence case does not apply (avoid stacking redundant bold micro-labels above every heading). Keep native terminal periods on full sentences (`요`/`다` + `.` or `。`), omit them on buttons, labels, and titles, and never mix full-width (`、。「」` or `，。“”`) with Korean Latin punctuation on the same screen.
