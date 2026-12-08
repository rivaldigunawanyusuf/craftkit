# Cross-platform apps, games, and developer tools

Apply platform-native ergonomics, artistic readability, and responsive control systems across mobile apps, desktop applications, games, interactive 2D/3D works, and command-line tools. Pair visual polish here with [design-tokens.md](design-tokens.md) and [accessibility-wcag.md](accessibility-wcag.md).

## 1. Mobile applications (iOS, Android, Flutter, React Native)

- **Safe areas and hardware cutouts**: Respect top status bars, camera cutouts, dynamic islands, rounded screen corners, and bottom gesture/home indicators using platform safe-area insets. Keep full-bleed backgrounds edge-to-edge while keeping interactive controls strictly inside safe regions.
- **Thumb-zone ergonomics and touch sizing**: Place primary creation, confirmation, and navigation controls within natural single-hand reach. Enforce minimum `44x44pt` (iOS) or `48x48dp` (Android) hit targets, even when the visible glyph is smaller.
- **Dynamic type and orientation resilience**: Support OS font-scale settings without clipping labels or breaking card layouts. Wrap scroll containers inside flexible bounds (`flex-wrap`, dynamic heights) across portrait, landscape, foldables, and split-screen modes.
- **Purposeful haptics and network realism**: Trigger lightweight OS feedback ticks strictly on meaningful state changes (confirmation, boundary snap, error), never on every tap. Design offline caches, retry banners, optimistic UI rollbacks, and background-to-foreground state restoration as defaults.

## 2. Desktop applications (Native, Tauri, Electron, Qt)

- **Multi-monitor and HiDPI fidelity**: Scale crisp vector icons, canvas buffers (`devicePixelRatio`), and split-pane layouts smoothly across mixed-DPI displays and arbitrary window resize drags without clipping toolbars or collapsing panes.
- **Keyboard-first velocity and undo history**: Provide a unified command palette (`Cmd/Ctrl+K`), discoverable menu/button keycap hints, standard OS shortcuts (Save, Close, Preferences, Find), and dependable multi-step Undo/Redo stacks on creative or document editors.
- **Window chrome, file workflows, and persistence**: Respect platform window button placement, native Open/Save dialogs, clean drag-and-drop dropzones, and automatic restoration of window geometry, split ratios, and active tabs across restarts.

## 3. Games, interactive 2D/3D, and creative coding

### Visual and artistic clarity

- **Value and silhouette separation**: Separate interactive foreground characters, projectiles, and hazards clearly from midground structures and distant backgrounds through value contrast, atmospheric depth, rim light, or subtle outline weight. Test legibility in grayscale so action stays clear without relying on hue alone.
- **Color scripting and accessible feedback**: Pair every color-coded faction, rarity, health state, or hazard indicator with shape, icon, pattern, audio, or text cues so color-vision deficiencies never hide gameplay information. Keep bloom, chromatic aberration, film grain, and post-processing restrained so sharp focal readability stays intact.
- **Diegetic chrome and HUD safe zones**: Keep edges clear for overscan/safe margins and favor subtle in-world indicators (diegetic meters, world-space reticles, contextual audio) over cluttered modal overlays during active play.

### Game feel, simulation, and input parity

- **Decoupled timestep and interpolation**: Run deterministic physics and gameplay simulation on a fixed timestep (`dt`) separate from variable-rate rendered frames with transform interpolation so slow or 120Hz+ displays play identically.
- **Responsive controls and tactile juice**: Incorporate crisp startup curves, brief input buffering (pre-landing jump/action queues), forgiveness windows like coyote time where genre-appropriate, directional camera look-ahead, and optional tunable hitstop or subtle camera micro-impulse on heavy impacts. Keep all screen shake optional or scalable down to zero.
- **Multi-input parity and remapping**: Support keyboard/mouse, standard gamepads (with automatic glyph swaps for controller vs keyboard prompts), and touch controls cleanly. Allow key and button remapping alongside adjustable look sensitivity and deadzones.

### Audio mixing and comfort safety

- **Clean headroom and separate sliders**: Leave peak headroom below clipping, apply subtle ducking when dialogue or alerts play, and separate Master, Music, SFX, Ambience, and Voice volume sliders cleanly. Provide optional visual captions or directional sound indicators.
- **Creative coding and safety controls**: Seed procedural noise, shaders, and generative geometry cleanly when reproducibility is needed, bound particle counts and overdraw, and include photosensitivity/reduced-motion controls that clamp flashing luminance, camera shake, and rapid full-screen pulses.

## 4. Command-line tools and developer utilities

- **Predictable streams and machine output**: Send primary structured results to `stdout` and diagnostics, spinners, or warnings to `stderr`. Support `--json` (or newline-delimited JSON) for scripting alongside readable terminal tables, respect `NO_COLOR` / `--no-color`, and fall back automatically when `stdout` is not a TTY.
- **Exit codes and safe mutations**: Return distinct non-zero exit codes for invalid arguments vs runtime/permission failures, print direct actionable errors with the exact recovery flag or command, and guard destructive file or infrastructure mutations with `--dry-run`, clear diff previews, or explicit `--yes` confirmation flags.
