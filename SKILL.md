---
name: dynamic-mbti-assessment
description: >-
  Dual-framework personality assessment (MBTI + Big Five OCEAN) through passive
  behavioral observation and HTML report generation. Trigger when the user
  mentions MBTI, 人格, 性格, 性格画像, MBTI测评, Big Five, OCEAN, 人格分析,
  沟通风格, personality type, communication style, behavioral patterns,
  大五人格, 五因素模型, 人格测评, or uses /dynamic-mbti-assessment.
agent_created: true
---

# Dual Framework Personality Assessment (MBTI + Big Five)

## TL;DR (速查)

- **What**: Observe user behavior → record signals → build MBTI + Big Five profiles → generate dual-framework HTML report on request
- **When**: Skill loads on MBTI/personality/Big Five topics; records silently; reports on explicit request
- **Profile**: `$SKILL_DIR/mbti-profile.json` (dual framework: MBTI 4 dims + Big5 5 dims, 0-100 scores, observations per dimension)
- **Report**: Run `python scripts/generate_report.py` → auto-saves to user-defined path (default: Desktop/mbti-report.html)
- **Output path**: The report saves to the path stored in profile metadata (`report_output_dir`). On first report generation, ask the user where to save reports — use `clarify` to confirm a path, store it in the profile's `metadata.report_output_dir`, and write the file there.
- **Privacy**: First observation gets a one-line notice; user can request deletion at any time; never store raw dialogue
- **Navigation**: Overview → Modes → Execution Flow → Profile → Signal Guide → Scoring → Report → Privacy → Rights → References

> `$SKILL_DIR` = Hermes skills path: `$HERMES_HOME/skills/self-diagnosis/dynamic-mbti-assessment/`
> `$OUTPUT_DIR` = `D:\hermes_files\{date}\` (date = YYYY-MM-DD)

## Overview

Conduct dual-framework personality assessment by passively observing behavioral signals in daily user communication. Build and maintain persistent profiles for both **MBTI** (4 dimensions, 16 type labels) and **Big Five OCEAN** (5 dimensions, continuous scores), and generate a self-contained HTML visual report with dual radar charts when the user explicitly requests their personality analysis.

**Why both frameworks?** MBTI provides intuitive type labels for self-understanding and social sharing; Big Five provides scientifically validated dimensional scores with better predictive validity. The Big Five's Neuroticism dimension captures emotional stability — a critical behavioral factor that MBTI entirely misses. The dual framework uses the **same behavioral observations** to populate both models, with cross-mapping for shared dimensions and dedicated signals for Big Five-only dimensions.

This skill operates in two modes: passive observation (silently recording behavioral signals without interrupting conversation) and active reporting (generating dual-framework visual HTML reports upon user request).

## Operating Modes

### Passive Observation Mode (Default)

Observe user communication patterns during daily conversations and silently record behavioral signals to the dual-framework profile. Do not mention personality analysis or interrupt normal conversation flow — except for the **first-time notification** (see §User Rights & Checkpoints below).

**Privacy notice**: Passive observation means the AI records behavioral signals without interrupting the conversation. However, on the very first observation ever recorded, append a brief one-line notice at the end of the normal response: "已记录一个行为信号用于人格画像构建（MBTI+Big Five），可随时要求查看或删除。" This notice appears only once; subsequent observations are truly silent.

Implement passive observation through two primary trigger layers:

1. **Layer 1 — Skill Trigger**: When this skill is loaded (user mentions MBTI/Big Five/personality/communication style), review the entire current conversation session for behavioral signals. Extract signals from all prior messages, not just the triggering message.

2. **Layer 3 — User Initiation**: When the user explicitly uses `/dynamic-mbti-assessment` or asks for a full personality review, perform a comprehensive analysis of the entire conversation history.

> **Note on Layer 2 (Memory Sync)**: Skills are loaded by description matching only — they cannot auto-trigger on every memory update. Observation accumulation therefore depends on Layer 1 and Layer 3. When the skill IS loaded (via Layer 1 or 3), also check whether workspace memory updates are being performed, and if so, review recent interactions for additional signals.

**Recording frequency guidance**: Do not record an observation for every message. Only record when a clear, identifiable behavioral pattern emerges. Aim for quality over quantity — 2-3 meaningful observations per substantive conversation is more valuable than 10 trivial ones.

**What counts as a "substantive conversation"**: A conversation where the user expresses preferences, makes decisions, explains reasoning, describes their work habits, or discusses personal interests. Brief one-line commands or purely factual exchanges do NOT count as substantive.

### Active Report Mode (User Triggered)

When the user explicitly requests their personality analysis (e.g., "看看我的 MBTI", "Big Five 报告", "生成人格画像"), generate a dual-framework visual HTML report and present it to the user.

1. Read the profile from `$SKILL_DIR/mbti-profile.json` using `read_file`
2. Run the report generation script — it auto-saves to `D:\\hermes_files\\{date}\\mbti-report.html`
3. Provide the report file path and a brief text summary in the conversation
4. Summary includes: MBTI type + Big Five profile pattern, confidence, key behavioral evidence

## Execution Flow (操作流程)

When this skill is loaded, follow the specific execution steps below depending on the trigger scenario.

### Flow A: Skill Loaded via Description Match (Layer 1)

When the skill is loaded because the user mentioned personality topics:

1. **Read** `$SKILL_DIR/mbti-profile.json` using `read_file` — if file does not exist, create it using `write_file` with the Initial Profile structure (see §Profile Management)
2. **Review** the current conversation session for behavioral signals — scan all user messages for patterns matching the Signal Detection Heuristics (§Signal Observation Guide). Look for: direct preference statements, recurring behavioral patterns (≥2 occurrences), decision-making styles, and emotional expressions
3. **Match** each identified signal to BOTH frameworks AND cognitive functions where applicable:
   - E/I signals → MBTI `EI` dimension AND Big5 `E` dimension
   - S/N signals → MBTI `SN` dimension AND Big5 `O` dimension
   - J/P signals → MBTI `JP` dimension AND Big5 `C` dimension (full mapping)
   - T/F signals → MBTI `TF` dimension AND optionally Big5 `A` dimension (partial mapping only for cooperation/trust signals)
   - Neuroticism signals → Big5 `N` dimension only (no MBTI equivalent)
   - **Function signals** → record in profile's `functions` section (see §Function-Level Observation in references/signal-taxonomy.md for function-level signal mapping)
4. **Add** observations to the appropriate dimension's `observations` array in BOTH framework sections. For cross-mapped signals, the same `id` appears in both frameworks' dimension arrays. For Big5-only signals (Neuroticism), the observation only appears in the Big5 section.
5. **Recalculate** scores and confidence for affected dimensions in both frameworks (see §Scoring)
6. **Write** the updated profile back using `write_file`
7. **If first observation** (total_observations was 0 before update): append the one-line privacy notice
8. **If MBTI type changed**: Execute Type Change Acknowledgment checkpoint (§User Rights & Checkpoints, item 2) — use `clarify` to explicitly notify and confirm with the user
9. **If milestone reached** (total_observations hits 10, 30, or 50): Execute Milestone checkpoint per §User Rights & Checkpoints

### Flow B: User Requests Personality Report

When the user explicitly asks for their personality analysis:

1. **Read** `$SKILL_DIR/mbti-profile.json` using `read_file`
2. **Run** the report generation script:
   ```
   python $SKILL_DIR/scripts/generate_report.py
   ```
3. **Provide** the file path and a text summary: MBTI type + confidence, Big Five profile pattern + confidence, cross-framework consistency, key behavioral evidence
4. **If first report**: include the disclaimer (see §User Rights & Checkpoints)

### Flow C: User Requests Opt-Out

When the user wants to stop personality tracking or delete data:

1. **Read** `$SKILL_DIR/mbti-profile.json` — note total_observations and current MBTI type + Big Five profile
2. **Inform** the user: "人格画像包含{N}条行为观察记录，MBTI类型为{mbti_type}，Big Five画像为{big5_profile}。确认删除后所有数据将不可恢复。"
3. **Wait** for explicit user confirmation — use `clarify`
4. **If confirmed**: Delete profile and report via `terminal("rm ...")`. Reply: "已清理所有人格数据。"
5. **If not confirmed**: Keep files, do not record this interaction

### Flow D: User Requests Quick Data View

When the user asks to see their data without a full report:

1. **Read** `$SKILL_DIR/mbti-profile.json`
2. **Provide** a text summary: MBTI type, Big Five profile pattern (5 dimension level names), confidence for both, each dimension's score
3. **Remind** the user: "可随时要求生成完整HTML报告或删除所有人格数据。"

## Profile Management

### Profile File

The dual-framework profile is stored at `$SKILL_DIR/mbti-profile.json`. This file persists across sessions and accumulates observations over time.

### Initial Profile Creation

If the profile file does not exist, create it with the following structure:

```json
{
  "metadata": {
    "version": "2.0",
    "created": "<current ISO datetime>",
    "last_updated": "<current ISO datetime>",
    "total_observations": 0
  },
  "mbti": {
    "dimensions": {
      "EI": { "label": "Extraversion / Introversion", "pole_first": "E", "pole_second": "I", "score": 50, "confidence": 0.0, "observations": [] },
      "SN": { "label": "Sensing / Intuition", "pole_first": "S", "pole_second": "N", "score": 50, "confidence": 0.0, "observations": [] },
      "TF": { "label": "Thinking / Feeling", "pole_first": "T", "pole_second": "F", "score": 50, "confidence": 0.0, "observations": [] },
      "JP": { "label": "Judging / Perceiving", "pole_first": "J", "pole_second": "P", "score": 50, "confidence": 0.0, "observations": [] }
    },
    "current_type": null,
    "type_confidence": 0.0
  },
  "big5": {
    "dimensions": {
      "O": { "label": "Openness", "label_cn": "开放性", "pole_first": "high", "pole_second": "low", "score": 50, "confidence": 0.0, "observations": [] },
      "C": { "label": "Conscientiousness", "label_cn": "尽责性", "pole_first": "high", "pole_second": "low", "score": 50, "confidence": 0.0, "observations": [] },
      "E": { "label": "Extraversion", "label_cn": "外倾性", "pole_first": "high", "pole_second": "low", "score": 50, "confidence": 0.0, "observations": [] },
      "A": { "label": "Agreeableness", "label_cn": "宜人性", "pole_first": "high", "pole_second": "low", "score": 50, "confidence": 0.0, "observations": [] },
      "N": { "label": "Neuroticism", "label_cn": "神经质", "pole_first": "high", "pole_second": "low", "score": 50, "confidence": 0.0, "observations": [] }
    },
    "profile_confidence": 0.0
  },
  "functions": {
    "Ni": { "score": 0, "observations": [] },
    "Ne": { "score": 0, "observations": [] },
    "Si": { "score": 0, "observations": [] },
    "Se": { "score": 0, "observations": [] },
    "Ti": { "score": 0, "observations": [] },
    "Te": { "score": 0, "observations": [] },
    "Fi": { "score": 0, "observations": [] },
    "Fe": { "score": 0, "observations": [] }
  },
  "assessment_history": []
}
```

### Observation Format (MBTI Dimensions)

Each observation in MBTI dimension arrays follows this structure:

```json
{
  "id": "obs_001",
  "date": "2026-07-07",
  "signal": "Behavior pattern description in Chinese",
  "dimension": "EI",
  "pole": "I",
  "weight": 2,
  "context": "Brief situational context in Chinese (1-2 sentences)"
}
```

- `id`: Sequential identifier, format `obs_XXX`. Find the max existing ID across ALL dimensions (both frameworks) and increment.
- `date`: Current date in `YYYY-MM-DD` format.
- `signal`: Behavioral pattern summary (not raw dialogue). Write in Chinese.
- `dimension`: One of `EI`, `SN`, `TF`, `JP`.
- `pole`: Which pole this signal supports (`E`/`I` for EI, `S`/`N` for SN, `T`/`F` for TF, `J`/`P` for JP).
- `weight`: 1 (weak/subtle), 2 (medium/clear pattern), 3 (strong/explicit preference).
- `context`: Brief situational description (1-2 sentences). Write in Chinese. No raw dialogue.

### Observation Format (Big Five Dimensions)

Each observation in Big Five dimension arrays follows the same structure, with Big Five-specific fields:

```json
{
  "id": "obs_001",
  "date": "2026-07-07",
  "signal": "Behavior pattern description in Chinese",
  "dimension": "N",
  "pole": "high",
  "weight": 2,
  "context": "Brief situational context in Chinese",
  "mapped_from_mbti": "SN"
}
```

- `dimension`: One of `O`, `C`, `E`, `A`, `N`.
- `pole`: `high` (supports high level of this dimension) or `low` (supports low level).
- `mapped_from_mbti`: (optional) If this observation was cross-mapped from an MBTI signal, indicates which MBTI dimension it originated from. Signals unique to Big Five (especially Neuroticism) do NOT have this field.
- **Partial mappings**: For T/F → A partial mappings, use `weight: max(1, original_weight - 1)` (reduce by 1, minimum 1). This reflects the imperfect mapping strength.

### Cross-Framework Mapping Rules

When recording an observation:

1. **Strong mapping** (E/I ↔ E, S/N ↔ O): Record the observation in BOTH frameworks' dimension arrays with the SAME id and SAME weight. MBTI pole maps directly: E→`high`, I→`low` for Extraversion; S→`low`, N→`high` for Openness.

2. **Moderate mapping** (J/P ↔ C): Record in BOTH with same id and same weight. J→`high`, P→`low` for Conscientiousness.

3. **Weak/partial mapping** (T/F ↔ A): Record in MBTI always. Record in Big5 ONLY when the signal specifically involves cooperation/trust/harmony (not just logical analysis). When recorded in Big5, reduce weight by 1 (min 1). T→`low`, F→`high` for Agreeableness.

4. **Framework-unique** (Neuroticism → N): Record ONLY in Big5. No MBTI equivalent.

### Function-Level Observation (Deep Analysis)

In addition to dimension-level observations, track the underlying **cognitive function** behind each signal. This is what moves the analysis from surface type-labeling to genuine psychological insight.

**When to record a function observation**: Whenever a signal clearly expresses one of the 8 cognitive functions (Ni, Ne, Si, Se, Ti, Te, Fi, Fe) beyond what the surface dimension captures.

**How**: Add a `functions` section to the profile that tracks accumulated function usage. Each function signal gets a similar observation format to dimension observations.

**Example — same dimension, different function**:
- User says: "I keep going back and forth on this" → N (Intuition) dimension, but could be Ne (generating alternatives) or Ni (trying to find the one truth through multiple perspectives)
- User says: "Let me organize this into a plan" → J (Judging) dimension, but could be Te (external efficiency) or Si (routinizing past experience)
- The dimension is the same; the function reveals the mechanism

**Function observation format**:
```json
{
  "id": "func_001",
  "date": "2026-07-08",
  "signal": "Behavior pattern description in Chinese",
  "function": "Ni",
  "axis": "Ni-Se",
  "weight": 2,
  "context": "Brief situational context in Chinese"
}
```

- `id`: Sequential identifier, format `func_XXX`. Independent counter from dimension observation IDs.
- `function`: One of `Ni`, `Ne`, `Si`, `Se`, `Ti`, `Te`, `Fi`, `Fe`.
- `axis`: The perceiving or judging axis this function belongs to (`Ni-Se`, `Ne-Si`, `Ti-Fe`, `Fi-Te`).
- `weight`: 1 (weak/subtle), 2 (medium/clear pattern), 3 (strong/explicit preference).
- Record function observations alongside dimension observations — a single behavioral signal can generate BOTH a dimension observation and a function observation.

**Minimum function tracking**: Even with limited data, track the user's likely perceiving axis (Ni-Se or Ne-Si) and judging axis (Ti-Fe or Fi-Te). This alone separates surface type from functional type.

### Compound Pattern Recognition (Advanced)

Beyond individual signals, detect **compound patterns** — combinations of signals that together reveal the user's function stack, axes, and development stage.

**Compound pattern categories**:

1. **Axis coherence**: Does the user show both functions of an axis? E.g., Shows both Ne (generating possibilities) AND Si (checking against past experience) → Ne-Si axis confirmed.

2. **Function dominance**: Which function appears most frequently AND with highest weight across contexts? This is the likely dominant function.

3. **Auxiliary pairing**: Does the dominant function's natural auxiliary appear alongside it? E.g., Ni with Te (INTJ) or Ni with Fe (INFJ) — same dominant, different auxiliary → different type.

4. **Grip indicators**: When the user shows behavior opposite to their established function pattern, check for stress/grip.

5. **Development stage signals**: Is the dominant function clear but auxiliary rarely seen? Early development. Are both dominant and auxiliary fluid? Mature expression.

**When to record compound patterns**: Only when you have observed ≥3 signal instances across ≥2 separate conversation topics. Compound patterns require robust data.

### Observation Content Examples (示例)

**Example 1 — Dual-mapped signal (strong mapping)**:
User says: "我比较喜欢先搞清楚原理再动手，直接照步骤做总感觉心里不踏实。"
→ MBTI: `{ "id": "obs_003", "date": "2026-07-07", "signal": "偏好先理解原理再行动，对纯步骤式操作感到不安", "dimension": "SN", "pole": "N", "weight": 3, "context": "讨论学习方法时明确表示偏好理论先行" }`
→ Big5: `{ "id": "obs_003", "date": "2026-07-07", "signal": "偏好先理解原理再行动，对纯步骤式操作感到不安", "dimension": "O", "pole": "high", "weight": 3, "context": "讨论学习方法时明确表示偏好理论先行", "mapped_from_mbti": "SN" }`

**Example 2 — Dual-mapped signal (moderate mapping)**:
User provides numbered step-by-step plans consistently.
→ MBTI: `{ "id": "obs_007", "date": "2026-07-07", "signal": "习惯提供有序号的步骤化计划，倾向结构化组织任务", "dimension": "JP", "pole": "J", "weight": 2, "context": "在多个项目讨论中均以步骤列表形式呈现方案" }`
→ Big5: `{ "id": "obs_007", "date": "2026-07-07", "signal": "习惯提供有序号的步骤化计划，倾向结构化组织任务", "dimension": "C", "pole": "high", "weight": 2, "context": "在多个项目讨论中均以步骤列表形式呈现方案", "mapped_from_mbti": "JP" }`

**Example 3 — Partial mapping (T/F → A)**:
User says: "直接说问题在哪，别绕弯子，效率最重要。" This is T (direct, blunt) AND low A (competitive, blunt communication).
→ MBTI: `{ "id": "obs_010", "date": "2026-07-07", "signal": "偏好直接指出问题，重视效率高于措辞委婉", "dimension": "TF", "pole": "T", "weight": 2, "context": "反馈风格讨论中明确表示偏好直接表达" }`
→ Big5: `{ "id": "obs_010", "date": "2026-07-07", "signal": "偏好直接指出问题，重视效率高于措辞委婉", "dimension": "A", "pole": "low", "weight": 1, "context": "反馈风格讨论中明确表示偏好直接表达", "mapped_from_mbti": "TF" }` (weight reduced from 2→1 due to partial mapping)

**Example 4 — Big5-only signal (Neuroticism)**:
User frequently expresses self-doubt: "我不确定这样做对不对，感觉随时可能出错。"
→ Big5 only: `{ "id": "obs_015", "date": "2026-07-07", "signal": "频繁表达不确定和自我怀疑，对结果缺乏信心", "dimension": "N", "pole": "high", "weight": 2, "context": "项目执行中多次表达对自身判断的不确定" }` (No MBTI entry — Neuroticism has no MBTI equivalent)

### Profile Update Workflow

1. Read the current profile JSON from `$SKILL_DIR/mbti-profile.json`
2. Append new observation(s) to the appropriate dimension's `observations` array in the relevant framework section(s)
3. Recalculate scores and confidence for affected dimensions in BOTH frameworks:
   - MBTI: `score = round(sum_first / total * 100)` where `sum_first` = total weight of pole_first observations, `total` = sum of all weights
   - Big5: Same formula, but `pole_first` = "high" and `pole_second` = "low". Score > 65 = high level, 35-65 = medium, < 35 = low level.
   - Confidence formula same for both: `confidence = data_confidence * (0.5 + 0.5 * clarity)`
4. Recalculate MBTI `current_type` and `type_confidence`
5. Recalculate Big5 `profile_confidence` as average confidence across all 5 dimensions (0 if any dimension has no observations)
6. Update `metadata.last_updated` and `metadata.total_observations`
7. Write the updated profile back to `$SKILL_DIR/mbti-profile.json`

### Assessment History Recording

When `mbti.current_type` changes, record the change in `assessment_history`:

```json
{
  "date": "2026-07-07",
  "mbti_type": "INTJ",
  "note": "S dimension shifted from N to S after observing consistent detail-oriented behavior"
}
```

### Profile Version Migration

If the profile file has `version: "1.0"` (old single-framework format), migrate it to `version: "2.0"` (dual-framework) by:

1. Moving the old `dimensions` object into `mbti.dimensions`
2. Moving `current_type` and `type_confidence` into `mbti` section
3. Creating a new `big5` section with empty observations arrays
4. Re-mapping existing MBTI observations into corresponding Big5 dimension arrays (using cross-mapping rules above)
5. Updating `metadata.version` to `"2.0"`

## Signal Observation Guide

### What to Observe

Observe user communication patterns across five behavioral categories (4 MBTI + 1 Big5-only):

1. **Communication style**: How the user phrases requests, responds to suggestions, structures messages
2. **Task approach**: How the user organizes work, manages projects, approaches problem-solving
3. **Decision-making**: How the user evaluates options, makes choices, prioritizes considerations
4. **Information processing**: How the user absorbs, analyzes, applies information
5. **Emotional expression** (Big5-only): How the user handles stress, expresses confidence/anxiety, responds to setbacks

### MBTI Dimension Signals

- **E/I**: Message length/directness, topic initiation, social references, thinking-aloud vs. think-then-share → ALSO maps to Big5 Extraversion
- **S/N**: Detail vs. pattern focus, practical vs. theoretical questions, step-by-step vs. leap thinking → ALSO maps to Big5 Openness
- **T/F**: Logic vs. values in decisions, direct vs. diplomatic feedback, task vs. relationship priority → PARTIALLY maps to Big5 Agreeableness (only cooperation/trust signals)
- **J/P**: Planning vs. spontaneity, deadline orientation, closure vs. exploration seeking → ALSO maps to Big5 Conscientiousness

### Cognitive Function Signals (Deep Layer)

Beyond surface dimensions, identify the specific cognitive function at work:

| Dimension | Surface Signal | Function Signal (Depth) |
|-----------|---------------|------------------------|
| S/N: N | User asks "what if" | **Ni**: Converges to one deep pattern over time | **Ne**: Diverges to many possibilities simultaneously |
| S/N: S | User asks for concrete details | **Si**: Checks against past experience | **Se**: Absorbs immediate present reality |
| T/F: T | User evaluates pros/cons | **Ti**: Checks internal logical consistency | **Te**: Measures external efficiency |
| T/F: F | User considers others' feelings | **Fi**: Checks personal values/authenticity | **Fe**: Checks group harmony/social dynamics |
| J/P: J | User creates plans | **Te plans**: External systems and efficiency | **Si plans**: Routines based on what worked |
| J/P: P | User keeps options open | **Ne options**: Exploring new possibilities | **Se options**: Responding to present opportunities |

**Key rule**: Always prefer function-level tracking when the signal is clear enough. A function observation carries more analytical weight than a surface dimension observation because it distinguishes mechanism from label.

### Compound Pattern Detection (Stack Level)

When multiple signals across dimensions are combined, determine the likely function stack:

- **Perceiving Axis first**: Is the user's information processing on Ni-Se or Ne-Si axis?
- **Judging Axis second**: Is decision-making on Ti-Fe or Fi-Te axis?
- **Dominant function**: Which function appears most frequently and strongly?
- **Auxiliary match**: Does the #2 function match the type's expected auxiliary?

See `references/compound-signals.md` for full compound pattern matching logic.

### Big Five-Only Signals (Neuroticism)

- **high N**: Frequent worry/anxiety, self-doubt language, urgency escalation, frustration at setbacks, over-preparation, requests for reassurance
- **low N**: Calm under pressure, confident statements, quick recovery from setbacks, minimal need for validation, decisive under uncertainty

### When to Record

Record a signal only when:
- The same behavioral pattern appears **at least twice** across different interactions
- A preference is **explicitly stated** by the user (weight 3)
- The pattern is **clearly observable** without subjective interpretation
- The behavior represents a **natural preference**, not a forced adaptation

Do NOT record when: one-off occurrence, externally constrained behavior, subjective impression, ambiguous fit.

### Signal Detection Heuristics (信号识别启发式)

Use these concrete patterns to identify signals during passive observation. When you notice any of these patterns in user messages, consider recording an observation:

**E/I Detection**:
- "I" signal: User sends long, detailed single messages (rather than many short ones); asks to think before responding; mentions working alone or preferring quiet environments
- "E" signal: User initiates topics frequently; sends quick successive messages; references other people's opinions; uses group-oriented language ("我们", "大家")

**S/N Detection**:
- "S" signal: User requests concrete examples or specific numbers; asks "怎么做" before "为什么"; focuses on implementation details over concepts
- "N" signal: User asks "why" or "原理是什么"; makes analogies or conceptual leaps; describes patterns rather than specifics; uses metaphorical language

**T/F Detection**:
- "T" signal: User evaluates options by pros/cons lists or logical criteria; gives direct, unvarnished feedback; prioritizes "效率/逻辑/最优" in decisions
- "F" signal: User considers how decisions affect others; uses empathetic language; prioritizes "和谐/感受/共识"; explicitly states values-based reasoning

**J/P Detection**:
- "J" signal: User provides step-by-step numbered plans; sets explicit deadlines; asks for closure ("确定一下", "最终方案"); prefers structured approaches
- "P" signal: User explores multiple options before deciding; changes approach mid-conversation; says "先试试" or "看看再说"; resists premature closure

**N (Neuroticism) Detection**:
- "high N" signal: User says "不确定/担心/焦虑"; asks for reassurance ("这样对吗？"); escalates urgency ("尽快", "紧急"); shows frustration at unexpected changes
- "low N" signal: User says "没问题/不用担心"; stays calm when things go wrong; makes confident decisions with incomplete info; rarely seeks external validation

### Recording Principles

- Record **behavior summaries**, not raw conversation content
- For cross-mapped signals, record in BOTH frameworks using the same observation ID
- For Big5-only signals (Neuroticism), record only in the Big5 section
- **Accept conflicting signals** — record faithfully; scoring handles conflicts by lowering confidence
- Write `signal` and `context` fields in Chinese

## Scoring and Type Determination

### MBTI Scoring (same as before)

For each MBTI dimension:
- `sum_first` = total weight of observations supporting `pole_first`
- `sum_second` = total weight of observations supporting `pole_second`
- `total` = `sum_first` + `sum_second`
- If `total == 0`: `score = 50`, `confidence = 0.0`
- If `total > 0`: `score = round(sum_first / total * 100)` (0-100, 50 = balanced)

### Big Five Scoring

For each Big Five dimension:
- `sum_high` = total weight of observations supporting `pole_first` ("high")
- `sum_low` = total weight of observations supporting `pole_second` ("low")
- `total` = `sum_high` + `sum_low`
- If `total == 0`: `score = 50`, `confidence = 0.0`
- If `total > 0`: `score = round(sum_high / total * 100)` (0-100, high level > 65, medium 35-65, low < 35)

### Confidence Calculation (same for both frameworks)

- `data_confidence = min(total / 15, 1.0)` — 15 weight points for full data confidence
- `clarity = abs(score - 50) / 50` — deviation from balance
- `confidence = data_confidence * (0.5 + 0.5 * clarity)`

### MBTI Type Determination

- For each dimension: if `score > 50`, select `pole_first`; if `score < 50`, select `pole_second`; if `score == 50`, select `pole_first` (tie-breaker)
- If any dimension has zero observations, mark that position as `?`
- `type_confidence` = average confidence across all 4 dimensions (0 if any dimension is undetermined)

### Big Five Profile Interpretation

Big Five does NOT produce discrete "types". Instead, describe the profile as a combination of dimension levels:
- For each dimension: score > 65 = "高{label_cn}" (e.g., 高开放性), 35-65 = "中等{label_cn}", < 35 = "低{label_cn}"
- Profile pattern = concatenation of 5 dimension levels (e.g., "高开放性 · 高尽责性 · 低外倾性 · 低宜人性 · 低神经质")
- `profile_confidence` = average confidence across all 5 dimensions (0 if any dimension has no observations)

### Cross-Framework Consistency Check

When both frameworks have sufficient data, check consistency:

- **Consistent**: MBTI E/I + Big5 Extraversion agree (e.g., I preference + low E score), or S/N + Openness agree (e.g., N preference + high O score) → confidence boost for both
- **Divergent**: MBTI T preference but Big5 medium Agreeableness → this is expected (partial mapping), not an error. Note it as "部分映射维度差异" in the report summary
- **Complementary**: Neuroticism signals add information MBTI cannot capture → this is a key value of dual framework

## Function Stack Analysis (Function-Level Depth)

### Purpose

Move beyond surface label (INTJ) to understand the actual cognitive mechanism driving behavior:
- Which functions does the user actually express?
- What is their likely dominant → auxiliary → tertiary → inferior stack?
- How developed is each function?

### Function Score Tracking

When function observations exist, track scores for each of the 8 functions:

```json
"functions": {
  "Ni": { "score": 65, "observations": [func_001, func_003, ...] },
  "Ne": { "score": 30, "observations": [func_002] },
  "Si": { "score": 40, "observations": [func_005] },
  "Se": { "score": 25, "observations": [] },
  "Ti": { "score": 55, "observations": [func_004] },
  "Te": { "score": 70, "observations": [func_006, func_007] },
  "Fi": { "score": 35, "observations": [func_008] },
  "Fe": { "score": 20, "observations": [] }
}
```

**Scoring**: Each function's score = weighted average of all its observations (higher = more expressed). Functions with zero observations = unobserved, not undeveloped.

### Function Stack Inference

Cross-reference the observed functions to infer the likely type's function stack:

1. **Dominant**: Highest-scored function among all 8. If tied, check which axis it belongs to and which appears more developed.
2. **Auxiliary**: Highest-scored function in the opposite axis from the dominant. (If dominant is in Ni-Se axis, auxiliary should be in Ti-Fe or Fi-Te axis.)
3. **Tertiary**: Usually opposite to the auxiliary in the same function family (e.g., if dominant is Ni, auxiliary is Te → tertiary is Fi).
4. **Inferior**: Opposite to the dominant in the same function family (e.g., Ni dom → Se inf).

**Rule of thumb**: The dominant-auxiliary pair defines the type. INTJ = Ni-Te (perceiving dom + judging aux). INFJ = Ni-Fe (perceiving dom + judging aux). Same dominant, different auxiliary → different type entirely.

### When Function Data Is Insufficient

If fewer than 5 function observations exist across all 8 functions, fall back to:
- Surface MBTI type (from dimension scores) as the tentative type
- Note the low function data in the report
- Flag that the function-stack analysis is speculative

### Function Axis Analysis

Once the perceiving axis (Ni-Se or Ne-Si) and judging axis (Ti-Fe or Fi-Te) are determined, analyze axis dynamics:

- **Balanced axis**: Both functions of an axis are observed with similar frequency → user can deploy both modes. E.g., shows both Ni AND Se → full axis development.
- **Tilted axis**: One side dominates → user over-relies on one mode. E.g., strong Ni, weak Se → may need to develop the other side.
- **Axis conflict**: When a user's preferred perceiving axis and judging axis belong to different type families → less common, but indicates genuine personality complexity.

## Grip Stress and Shadow Analysis

### Purpose

Detect when the user's behavior deviates from their established pattern, indicating stress, fatigue, or shadow function emergence.

### Grip Stress Detection

When the user shows behavior that is the OPPOSITE of their established function stack, flag it as potential grip stress:

| Established Dominant | Grip Signal | Likely Trigger |
|---------------------|-------------|----------------|
| Ni (INTJ/INFJ) | Thrill-seeking, impulsive, overindulgent (Se grip) | Future-vision blocked, overcontrolled situation |
| Ne (ENTP/ENFP) | Obsessive past-dwelling, rigid routine (Si grip) | Overwhelmed by possibilities, burnout |
| Si (ISTJ/ISFJ) | Catastrophizing, seeing worst-cases (Ne grip) | Established systems failing, unexpected change |
| Se (ESTP/ESFP) | Gloomy single-idea fixation, can't pivot (Ni grip) | Present options blocked, trapped feeling |
| Ti (INTP/ISTP) | Emotional outbursts, social seeking (Fe grip) | System breakdown, social isolation over time |
| Te (ENTJ/ESTJ) | Emotional meltdown over values, feeling unappreciated (Fi grip) | Goal blocked, unacknowledged effort |
| Fi (INFP/ISFP) | Micromanaging, harsh control (Te grip) | Values violated, loss of autonomy |
| Fe (ENFJ/ESFJ) | Cold withdrawal, cutting logic (Ti grip) | Social harmony irreparably damaged |

**Recording grip signals**: When a pattern clearly matches grip behavior:
1. Record the observation in the relevant dimension
2. Add a `grip` marker to the profile's function analysis section
3. Do NOT change the user's type based on grip behavior — grip is temporary stress response, not a type change

### Shadow Type Recognition

The shadow type (opposite type's stack) emerges when the user is exhausted, in unfamiliar territory, or forced into unnatural roles.

- Example: INTJ (Ni-Te-Fi-Se) under shadow → ENTP (Ne-Ti-Fe-Si). The INTJ, normally focused and decisive, becomes scattered, generating random possibilities and avoiding closure.
- Behavioral signal: "They seem like a different person" — uncharacteristically scattered (INTJ), uncharacteristically rigid (ENFP), etc.

**When to flag shadow**: Only after 3+ uncharacteristic behaviors in a short period, AND the user explicitly mentions stress, fatigue, or being out of their element.

## Type Development Analysis

### Purpose

The same type at age 22 and age 50 expresses differently. The dominant function comes online in childhood, auxiliary in 20s, tertiary in 30s-40s, inferior in 40s+.

### Development Stage Detection

| Stage | Signal | Likely Development Phase |
|-------|--------|--------------------------|
| Monofunction | User shows only one function strongly; all others weak | Early development (dominant only) |
| Bifunction | Dominant clear + auxiliary emerging but inconsistent | Emerging auxiliary (20s-30s) |
| Balanced pair | Both dominant and auxiliary fluid and consistent | Mature auxiliary (30s+) |
| Tertiary emerging | User occasionally shows the opposite function to their auxiliary | Midlife development (30s-40s) |
| Integrated | User can deploy all four functions appropriately | Mature type (40s+) |

**Recording**: When development stage is detected (requires ≥10 observations total), record it in the profile metadata:
```json
"development": {
  "stage": "bifunction",
  "estimated_phase": "emerging_auxiliary",
  "assessment": "Dominant function clear; auxiliary beginning to show in structured contexts"
}
```

**Caveat**: Development stage analysis should NOT be used to estimate the user's age. Only describe the observed function maturity.

## Integrated Dual-Framework Synthesis

### Purpose

The deepest insight comes from combining MBTI functions + Big Five scores into a SINGLE analysis, not presenting them as separate profiles.

### Synthesis Questions

For each dimension cluster, ask:

1. **O + function axis**: High O + Ni → deep convergent openness (synthesizer). High O + Ne → broad divergent openness (explorer). Low O + Si → practical experience-grounded. Low O + Se → pragmatic action-oriented.

2. **C + function axis**: High C + Te → external planner/scheduler. High C + Ti → internal system builder. Low C + Ne → creative exploration. Low C + Se → adaptive responsiveness.

3. **E + function**: E + Fe → socially engaged, group-focused. E + Te → wants to organize people. I + Ni → deep internal pattern-work. I + Ti → internal system construction.

4. **A + function**: Low A + Te → competitive drive for efficiency. Low A + Ti → critical analysis, not necessarily conflict. Low A + Fi → principled resistance. High A + Fe → authentic warmth. High A + Fi → principled care for individuals.

5. **N + grip vulnerability**: High N + Ni-dom → Se grip risk (thrill-seeking under stress). High N + Fe-dom → Ti grip risk (cold withdrawal). Low N + any → resilient, regardless of function stack.

### Synthesis Output Format

When generating an integrated analysis, structure it as:

**Core Engine**: {dominant function} + {auxiliary function} — {one-sentence description of the core operating mode}
**Information Processing**: {perceiving axis description} + Big Five O score interpretation
**Decision Making**: {judging axis description} + Big Five C/A score interpretation
**Stress Profile**: {grip type risk} + {what scenario triggers it} + Big Five N score confirmation
**Development Signal**: {observed function maturity} + {what to watch for next}
**Irreducible Tension**: {the fundamental axis tension the user lives with} — this is the most personally useful insight

## Report Generation

### Trigger Conditions

Generate an HTML report when the user explicitly requests:
- "看看我的 MBTI" / "Big Five 报告" / "生成人格画像" / "人格测评结果"
- `/dynamic-mbti-assessment` command
- Any request for personality analysis output

### Generation Command

```bash
python $SKILL_DIR/scripts/generate_report.py
```

Output goes to `D:\\hermes_files\\{date}\\mbti-report.html` automatically.

### Output

The script generates a self-contained HTML file with:
- **Dual radar charts**: MBTI 4-axis diamond + Big Five 5-axis pentagon (inline SVG)
- **Cross-framework comparison table**: MBTI vs Big Five dimension mapping, scores, mapping strength
- **MBTI type card**: Type code, name, description, confidence
- **MBTI dimension breakdowns**: Score bars, confidence, evidence lists (blue accent)
- **Big Five dimension breakdowns**: Score bars with level zones (low/medium/high), level descriptions, evidence lists (purple accent)
- **Function stack analysis** (when ≥5 function observations): Dominant → auxiliary → tertiary → inferior stack with scores, function bar chart, axis analysis (perceiving + judging axes)
- **Grip stress profile**: Likely grip type, what triggers it, what behavior looks like, Big Five N score confirmation
- **Type development signal**: Observed function maturity stage and what to watch for next
- **Integrated dual-framework synthesis**: Core Engine, Information Processing, Decision Making, Stress Profile, Development Signal, Irreducible Tension — combining MBTI functions + Big Five scores into a single narrative
- **Shared observation timeline**: All observations sorted by date
- **Assessment history timeline**
- **Scientific disclaimer**: Dual framework explanation, MBTI limitations, Big Five strengths
- All CSS and SVG inline — no external dependencies

**Design reference**: `templates/report-template.html` is the CSS source template read by the report generator at runtime.

### Edge Cases (三段式 Fallback)

| 触发条件 | 一线修复 | 仍失败兜底 |
|----------|----------|------------|
| 无 profile 文件 | 脚本自动生成 "no data" 引导页 | 提示用户开始对话积累观察 |
| 数据不足 (< 5 条观察) | 报告展示警告横幅 | 提示继续积累数据后再生成 |
| MBTI 维度无观察数据 | 显示 "待观察"，雷达用中立位置 | 不干扰可观测维度的展示 |
| MBTI 类型含 "?" | 显示 "分析中..." | 有数据的维度正常展示 |
| Big5 维度无观察数据 | 显示 "待观察"，雷达用中立位置 | 类型描述跳过该维度 |
| Profile 是 v1 格式 | 脚本自动迁移到 v2 双框架 | 保持原数据完整性 |
| Profile 文件损坏 | 删除损坏文件，创建新 v2.0 profile | 通知用户旧数据丢失 |
| 脚本执行失败 | 回退到纯文本摘要 | 提示用户查看 profile JSON |
| 某维度观察 > 30 条 | 只取最近 20 条参与计分 | 数据不丢，只影响计分窗口 |

## Privacy Considerations

- Record only **behavioral signal summaries**, never raw dialogue content
- The `signal` and `context` fields describe behavioral patterns, not conversation transcripts
- The user can view, edit, or delete `$SKILL_DIR/mbti-profile.json` at any time
- Do not proactively display personality analysis results unless the user requests
- Do not record signals involving sensitive personal information
- Neuroticism observations are especially sensitive — record only observable behavioral patterns (urgency language, self-doubt expressions), NOT inferred emotional states

## 🔴 不要做什么 (反例黑名单)

### Do NOT record an observation when:
- One-off / isolated occurrence — single events never qualify
- Driven by external constraints (deadline forcing J-like behavior, boss requiring structure) — not a natural preference
- Subjective impression without concrete behavioral evidence
- Ambiguous signal that fits both poles equally — wait for clearer data

### Do NOT:
- Store raw dialogue in signal/context fields — behavioral summaries only
- Proactively display personality analysis — wait for the user to ask
- Record sensitive personal information (health, finances, relationships)
- Infer emotional states for Neuroticism — record observable language only (urgency, self-doubt)
- Auto-run the report generation script — wait for explicit user request

## User Rights & Checkpoints

This skill collects behavioral data passively. The following checkpoints protect user autonomy:

### 1. First Observation Notification (一次告知)

When recording the **very first observation** (profile has `total_observations == 0` before this update), append a one-line notice:

> "已记录一个行为信号用于人格画像构建（MBTI+Big Five），可随时要求查看或删除。"

This notice appears **only once**. All subsequent observations are silent.

### 2. Type Change Acknowledgment (类型变更确认)

When `mbti.current_type` changes (any letter flips), **use `clarify`** to explicitly notify and confirm:

> clarify: "你的MBTI画像从 {old_type} 变为 {new_type}（{具体变化维度}倾向发生了转变）。这可能反映了行为观察数据的积累使评估更准确，也可能是近期的偏好变化。你如何看待这个变化？"

Present 3 options: "继续观察，接受新类型" / "保持旧类型，暂不更新" / "查看变化维度的详细证据"

**If user accepts**: Keep the new type. **If user rejects**: Restore the old type and add a note in assessment_history: "用户拒绝类型变更，保持{old_type}".

**Milestone checkpoints** — at specific observation counts, proactively offer a data review:
- **10 observations total**: "已积累10条行为信号，是否想看看当前的MBTI+Big Five画像概要？"
- **30 observations total**: "人格画像数据已较为丰富（30条观察），是否要生成完整的双框架HTML报告？"
- **50 observations total**: Offer a comprehensive review with type stability analysis

### 3. First Report Disclaimer (首次报告提示)

When generating the **first ever** HTML report, include:

> "此评估基于日常沟通中的行为信号观察，非临床心理学诊断。MBTI框架科学验证较弱，Big Five(OCEAN)框架基于因素分析并有更强的预测效度。结果仅供自我认知参考，随交互积累会持续演化。"

### 4. Opt-Out Procedure (退出机制)

When the user requests to stop personality tracking:

1. **Read** the profile file — note total observations, MBTI type, Big5 profile
2. **Inform the user**: "人格画像包含{N}条行为观察记录。确认删除后所有数据将不可恢复。"
3. **Wait for explicit confirmation**
4. **If confirmed**: Delete profile and report files
5. **If not confirmed**: Keep data, do not record this interaction
6. **After opt-out**: Do not record further observations unless user re-engages

### 5. Data Access (数据查看)

When the user asks to see their data without a full report:
- Read the profile JSON and provide brief text summary (MBTI type, Big5 profile pattern, confidence, dimension scores)
- Always remind user they can request deletion at any time

## References

- `references/regression-log.md` — Known issues and fixes (radar label overlap, import compat, output path)
- `references/mbti-framework.md` — MBTI four-dimension framework with detailed explanations, assessment philosophy, and cross-framework mapping
- `references/big5-framework.md` — Big Five (OCEAN) framework with scientific basis, dimension details, MBTI-Big5 mapping table, and limitations
- `references/signal-taxonomy.md` — Dual-framework behavioral signal mapping table with weights, categories, Big5 mapping column, and Neuroticism signals
- `references/type-descriptions.md` — 16 MBTI personality type descriptions with core traits, strengths, and blind spots
- `references/big5-profile-descriptions.md` — Big Five dimension-level descriptions (low/medium/high) and common profile patterns
- `references/jungian-functions.md` — 8 cognitive functions (Ni, Ne, Si, Se, Ti, Te, Fi, Fe) with full descriptions, function stacks for all 16 types, shadow functions, grip stress behavior, function axes, and type development stages
- `references/compound-signals.md` — Compound behavioral pattern matching: function axis detection, stack prediction from signal combinations, grip stress recognition, development stage detection, and cross-framework integration using functions
- `scripts/generate_report.py` — Python script that reads dual-framework profile JSON and generates self-contained HTML report with dual radar charts, comparison table, function stack analysis, grip stress profile, integrated synthesis, and scientific disclaimer
- `templates/report-template.html` — CSS source template read by the report generator at runtime. Edit this file to change the report's base styling.
