# Regression Log

## 2026-07-07 — Radar label overlap + import shadow

### Problem 1: `html.escape` AttributeError
[...existing content...]

## 2026-07-08 — Deep analysis overhaul: cognitive functions, grip stress, integrated synthesis

### What changed
The skill previously only tracked surface MBTI dimensions (E/I, S/N, T/F, J/P) and Big Five scores — labeling without mechanism. Added full Jungian cognitive function depth.

### Added references
- `references/jungian-functions.md` — 8 cognitive functions (Ni, Ne, Si, Se, Ti, Te, Fi, Fe), function stacks for all 16 types, shadow functions, grip stress, type development stages
- `references/compound-signals.md` — Compound pattern matching: function axis detection, stack prediction, grip recognition, cross-framework function integration

### Updated references
- `references/signal-taxonomy.md` — Added full function-level signal mapping with detection tables for all 8 functions + compound pattern tables

### Updated SKILL.md
- Added Function-Level Observation section — mechanism-tracking alongside dimension-tracking
- Added Compound Pattern Recognition — axis coherence, function dominance, auxiliary pairing
- Added Cognitive Function Signals section to Signal Observation Guide
- Added Compound Pattern Detection (Stack Level)
- Added Function Stack Analysis section — scoring, stack inference, axis analysis
- Added Grip Stress and Shadow Analysis — all 8 grip types with triggers
- Added Type Development Analysis — 5 development stages
- Added Integrated Dual-Framework Synthesis — Core Engine + axes + stress + tension as unified narrative

### Updated scripts/generate_report.py
- Added `infer_dominant_function()` — highest-scored function
- Added `infer_function_stack()` — dominant/auxiliary/tertiary/inferior from function scores + axis logic
- Added `generate_function_stack_html()` — stack row visualization + 8-function bar chart + axis analysis
- Added `generate_grip_stress_html()` — per-dominant-function grip analysis + Big5 N contextualization
- Added `generate_development_html()` — 5-stage function maturity detection
- Added `generate_integrated_synthesis_html()` — Core Engine + Info Processing + Decision + Stress + Tension as unified narrative
- Added DEEP_CSS for new section styling (section-card, stack-row, fn-bar, grip-card, dev-stage, synth-section)
- All new sections gracefully degrade when no function data exists

### Verification
- Module imports without errors
- Mock INTJ profile: inferred Ni→Te→Fi→Se stack (correct)
- Full report generated with all 4 new deep sections rendering
- HTML verified: 功能堆栈分析, 压力反应画像, 双框架整合分析, 核心引擎, 固有张力 all present
- **Symptom**: `AttributeError: 'str' object has no attribute 'escape'`
- **Root cause**: `generate_report.py` imported `import html`, but inside `generate_evidence_list()` and other functions the local variable is also named `html` (a string accumulator). Python resolved `html.escape()` against the local string instead of the module.
- **Fix**: Renamed import to `import html as html_module`, replaced all `html.escape(` calls with `html_module.escape(`.
- **File**: `scripts/generate_report.py`

### Problem 2: MBTI radar chart labels overlapping
- **Symptom**: 4 corners of the MBTI diamond chart each had 2 dimension labels at the same (x,y) position: S+F at top, E+P at right, I+J at left, N+T at bottom. Score labels also overlapped.
- **Root cause**: The MBTI diamond uses 4 axis angles (0°, 90°, 180°, 270°) for 4 dimensions (SN, EI, TF, JP), but 2 dimensions share each angle (SN+TF share the top/bottom axis, EI+JP share the left/right axis). The old offset logic only differentiated by angle, not by dimension.
- **Fix**: Added per-dimension label offset adjustments in `generate_mbti_radar_svg()`:
  - SN: first_x -= 20 (S shifts left), second_x -= 20 (N shifts left)
  - TF: first_x += 20 (T shifts right), second_x += 20 (F shifts right)
  - EI: first_y -= 15 (E shifts up), second_y += 15 (I shifts down)
  - JP: first_y -= 15 (J shifts up), second_y += 15 (P shifts down)
  - Score labels use same dimension-specific x/y offsets via `score_x_offset`/`score_y_offset`
- **Verification**: After fix, all 8 axis labels and 4 score labels occupy distinct positions.
- **File**: `scripts/generate_report.py`
