# Behavioral Signal Taxonomy — Dual Framework (MBTI + Big Five)

## Quick Lookup Index (速查索引)

| If user does this... | Likely dimension | Likely pole | Big5 mapping |
|----------------------|-----------------|------------|-------------|
| Sends long detailed messages, prefers to think alone | E/I → I | I → low E |
| Initiates topics, references others' views | E/I → E | E → high E |
| Asks "怎么做", wants concrete examples | S/N → S | S → low O |
| Asks "为什么", makes analogies and leaps | S/N → N | N → high O |
| Evaluates by pros/cons, gives direct feedback | T/F → T | T → low A (partial) |
| Considers others' feelings, seeks harmony | T/F → F | F → high A (partial) |
| Provides numbered step plans, sets deadlines | J/P → J | J → high C |
| Explores multiple options, says "先试试" | J/P → P | P → low C |
| Expresses worry, asks for reassurance | N only | high N |
| Stays calm under pressure, makes confident decisions | N only | low N |

Use this table for rapid signal identification. For full signal details and weights, consult the dimension-specific sections below.

## Weight Definitions

| Weight | Level | Criteria |
|--------|-------|----------|
| 1 | Weak | Single occurrence of a subtle indicator, or only evident in specific contexts |
| 2 | Medium | Clear behavioral pattern, corroborated from multiple angles |
| 3 | Strong | Highly definitive preference expression, repeatedly observed or explicitly stated by the user |

## General Observation Principles

1. **Observe patterns, not isolated events**: A single instance rarely qualifies as a signal. Look for recurring tendencies.
2. **Record behavior summaries, not raw dialogue**: The `signal` field describes the behavioral pattern; the `context` field provides brief situational context (1-2 sentences). Never store verbatim conversation text.
3. **Accept conflicting signals**: Conflicting observations are natural. Record them faithfully — the scoring algorithm handles conflicts by lowering confidence rather than forcing a premature judgment.
4. **Consider context**: Work-related conversations may amplify J/C and T/low-A signals; personal conversations may amplify F/high-A and P/low-C signals. Note the context when it's relevant.
5. **Avoid over-recording**: Do not record an observation for every message. Only record when a clear, identifiable behavioral pattern emerges.
6. **Distinguish preference from capability**: A person may be capable of both poles but naturally gravitates toward one. Observe what they prefer, not what they can do.
7. **Multi-framework mapping**: Each observation should map to both MBTI and Big Five where applicable. Some signals map to both frameworks; some are unique to one.

---

## E/I — Extraversion / Introversion ↔ Extraversion (E)

**Mapping**: Strong (near 1:1). E pole → high Extraversion; I pole → low Extraversion.

### Communication Style Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| E | 2 | Proactively initiates topics and asks many questions | high E | User opens conversations with new ideas or unprompted questions |
| E | 2 | Uses exclamation marks and emojis frequently; expressive tone | high E | Messages contain "!", emoji, and enthusiastic phrasing |
| E | 1 | Thinking aloud: shares thoughts before they are fully formed | high E | User posts incomplete ideas and iterates in conversation |
| E | 1 | Prefers rapid back-and-forth exchange | high E | User sends multiple short messages in quick succession |
| I | 2 | Sends brief, direct messages; tends to be concise | low E | User frequently responds with short, definitive answers |
| I | 2 | Structured, well-organized responses; thinks before writing | low E | User provides numbered lists, well-structured paragraphs |
| I | 1 | Rarely initiates topics; more responsive than proactive | low E | User mostly responds to prompts rather than starting new threads |
| I | 1 | Takes time to provide comprehensive, thorough responses | low E | User delivers detailed, well-thought-out answers after deliberation |

### Task Approach Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| E | 2 | References teamwork, collaboration, brainstorming | high E | User mentions "let's discuss", "team", "brainstorm together" |
| E | 1 | Uses conversation to clarify thinking | high E | User says "let me bounce this idea off you" |
| I | 2 | Prefers independent work and self-directed tasks | low E | User mentions "I'll handle this myself", "let me work through this alone" |
| I | 2 | Develops plans internally before sharing | low E | User presents well-formed solutions rather than work-in-progress |
| I | 1 | Focuses deeply on one task at a time | low E | User prefers sequential, focused work over multitasking |

### Decision-Making Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| E | 2 | Quick decisions; acts first, reflects later | high E | User says "let's just start and iterate" |
| E | 1 | Values immediate feedback and interaction | high E | User frequently asks for validation or reactions |
| I | 2 | Deliberate decisions; thorough research before committing | low E | User says "let me think about this", "I need more data" |
| I | 1 | Prefers to review options privately before discussing | low E | User brings pre-analyzed options to the table |

---

## S/N — Sensing / Intuition ↔ Openness (O)

**Mapping**: Strong. N pole → high Openness; S pole → low Openness.

### Information Processing Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| S | 2 | Focuses on concrete details, factual data, real examples | low O | User asks for specific numbers, dates, implementation details |
| S | 2 | References past experience; values proven methods and practicality | low O | User says "in my experience", "we've done this before" |
| S | 1 | Step-by-step, sequential thinking | low O | User prefers numbered instructions and clear procedures |
| S | 1 | Values accuracy and precision in language | low O | User corrects minor factual errors, asks for exact specifications |
| N | 2 | Focuses on patterns, possibilities, and big-picture implications | high O | User asks "what's the bigger picture?", "what does this trend mean?" |
| N | 2 | Uses metaphors, analogies, and abstract concepts | high O | User explains ideas through comparisons and conceptual frameworks |
| N | 1 | Cross-domain connections: links seemingly unrelated information | high O | User draws parallels from different fields or experiences |
| N | 1 | Future-oriented thinking; speculates about implications | high O | User frequently asks "what if", "what could happen next" |

### Communication Style Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| S | 2 | Asks "what" and "how" questions | low O | User focuses on "what exactly is this?" and "how do we implement it?" |
| S | 1 | Literal, precise language; avoids vague terms | low O | User specifies exact requirements and constraints |
| N | 2 | Asks "why" and "what if" questions | high O | User explores meaning, purpose, and hypothetical scenarios |
| N | 1 | Imaginative, figurative language | high O | User uses creative expressions and conceptual language |

### Task Approach Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| S | 2 | Follows established processes and standards | low O | User references SOPs, guidelines, established best practices |
| S | 1 | Values tested, proven approaches over novel ones | low O | User says "let's use what we know works" |
| N | 2 | Proposes innovative solutions; deviates from convention | high O | User suggests unconventional approaches, new frameworks |
| N | 1 | Shows restlessness with repetitive tasks | high O | User expresses desire for variety, challenges, novel problems |

---

## T/F — Thinking / Feeling ↔ Agreeableness (A) [Partial]

**Mapping**: Weak (partial). F pole → high Agreeableness; T pole → low Agreeableness. BUT T ≠ disagreeable, and A captures trust/cooperation beyond decision-making logic. T/F signals only PARTIALLY map to A — record the A mapping only when the signal specifically involves cooperation/trust/harmony, not when it's purely about logical analysis.

### Decision-Making Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| T | 2 | Analyzes pros and cons; logical reasoning chains | low A (partial) | User explicitly weighs trade-offs, lists pros/cons |
| T | 2 | Values fairness, consistency, and principle-based decisions | low A (partial) | User says "that's not fair", "we should apply the same rule" |
| T | 1 | Focuses on goals, efficiency, and measurable outcomes | — (no A mapping) | User prioritizes KPIs, metrics, ROI, performance |
| T | 1 | Detaches from emotional context when evaluating options | — (no A mapping) | User says "let's look at this objectively" |
| F | 2 | Considers impact on people; focuses on stakeholder feelings | high A | User asks "how will this affect the team?", "what do others think?" |
| F | 2 | Values harmony and consensus-building | high A | User says "let's find something everyone agrees on" |
| F | 1 | Decisions influenced by personal values and beliefs | high A (partial) | User references "what feels right", personal principles |
| F | 1 | Takes individual circumstances into account | high A (partial) | User advocates exceptions based on specific situations |

### Communication Style Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| T | 2 | Direct, objective feedback; sometimes perceived as blunt | low A | User gives straightforward critiques without softening |
| T | 1 | Calm, detached tone; focuses on the issue not the person | — (no A mapping) | User separates personal feelings from technical analysis |
| F | 2 | Diplomatic, considerate feedback; careful with wording | high A | User frames criticism constructively, considers the recipient |
| F | 1 | Uses emotionally expressive language | — (no A mapping) | User shares feelings, excitement, concern openly |

### Task Approach Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| T | 2 | Task-over-relationship priority; results-oriented | low A | User says "let's focus on getting this done first" |
| T | 1 | Critiques ideas directly; separates idea from person | low A (partial) | User evaluates proposals on their merits alone |
| F | 2 | Values team atmosphere, morale, and motivation | high A | User considers how changes affect team dynamics |
| F | 1 | Incorporates others' perspectives in feedback | high A | User asks for input before making unilateral decisions |

---

## J/P — Judging / Perceiving ↔ Conscientiousness (C) [Moderate]

**Mapping**: Moderate. J pole → high Conscientiousness; P pole → low Conscientiousness. C is broader than J/P — it includes achievement drive and self-discipline that J/P doesn't capture.

### Task Approach Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| J | 2 | Creates plans, schedules, to-do lists | high C | User provides numbered steps, milestones, timelines |
| J | 2 | Seeks task closure; values completion and deadlines | high C | User says "let's finalize this", "when can we close this?" |
| J | 1 | Prefers structure, routine, and predictability | high C | User establishes recurring processes, standard formats |
| J | 1 | Discomfort with ambiguity and open-ended situations | high C | User asks for clarification when scope is vague |
| P | 2 | Flexible, adaptive; works without rigid plans | low C | User says "let's figure it out as we go", "we'll adapt" |
| P | 2 | Keeps options open; avoids premature conclusions | low C | User says "let me explore more options first" |
| P | 1 | Burst-style work rhythm; non-uniform effort distribution | low C | User works intensely near deadlines rather than steadily |
| P | 1 | Thrives in changing, unpredictable environments | low C | User embraces pivots and scope changes |

### Communication Style Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| J | 2 | Asks about deadlines, timelines, and milestones | high C | User frequently references "when", "by what date" |
| J | 1 | Provides structured, organized responses | high C | User naturally formats answers with headers and lists |
| P | 2 | Flexible attitude toward deadlines | low C | User treats deadlines as guidelines, not absolutes |
| P | 1 | Exploratory, divergent responses | low C | User offers multiple possibilities rather than one clear answer |

### Decision-Making Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| J | 2 | Makes decisions quickly to move forward | high C | User says "let's decide now and adjust later" |
| J | 1 | Discomfort with ambiguity and open-endedness | high C | User pushes for clear specifications and defined scope |
| P | 2 | Delays decisions to gather more information | low C | User says "let me research this more", "I'm not ready to commit" |
| P | 1 | Comfortable with ambiguity and uncertainty | low C | User works effectively with incomplete information |

---

## N — Neuroticism (Big Five Only, No MBTI Equivalent)

This dimension has no MBTI mapping. All signals below only populate the Big Five Neuroticism profile.

### Communication Style Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| high N | 2 | Expresses worry, anxiety, or self-doubt frequently | high N | User says "I'm worried this won't work", "not sure I can handle this" |
| high N | 2 | Uses urgency language; escalates tone quickly | high N | User frequently says "ASAP", "urgent", "need this now" |
| high N | 1 | Reacts strongly to setbacks; frustration visible in messages | high N | User expresses strong disappointment or frustration at minor issues |
| high N | 1 | Self-critical language; frequently apologizes or minimizes achievements | high N | User says "sorry for the delay again", "it's probably nothing" |
| low N | 2 | Consistent calm, measured tone even under pressure | low N | User maintains composed responses during stressful discussions |
| low N | 2 | Expresses confidence and optimism in outcomes | low N | User says "we'll figure it out", "no worries", "I'm confident" |
| low N | 1 | Quick recovery from setbacks; moves on without dwelling | low N | User acknowledges problems briefly then pivots to solutions |
| low N | 1 | Comfortable sharing opinions without hedging | low N | User states positions directly without excessive qualifiers |

### Task Approach Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| high N | 2 | Requests reassurance or validation frequently | high N | User asks "is this right?", "does this look OK?", "are you sure?" |
| high N | 1 | Over-preparation; excessive checking and re-checking | high N | User reviews the same thing multiple times, asks for redundant confirmations |
| high N | 1 | Avoids tasks perceived as risky; prefers safe, proven approaches | high N | User declines to try new methods, sticks to what they know |
| low N | 2 | Takes calculated risks without excessive deliberation | low N | User says "let's try it", "we can pivot if needed" |
| low N | 1 | Minimal need for external validation | low N | User makes decisions independently, rarely asks "is this OK?" |

### Decision-Making Signals

| Pole | Weight | Signal Description | Big Five Mapping | Example Context |
|------|--------|--------------------|-----------------|-----------------|
| high N | 2 | Decision paralysis; over-analyzes options and fears making wrong choice | high N | User says "I keep going back and forth", "what if I choose wrong?" |
| high N | 1 | Choices driven by risk avoidance rather than opportunity maximization | high N | User consistently opts for the safest option over the best one |
| low N | 2 | Decisive under uncertainty; makes choices and adjusts if needed | low N | User says "let's decide and adjust later", comfortable with imperfect info |
| low N | 1 | Frames decisions as opportunities rather than risks | low N | User focuses on potential gains rather than potential losses |

---

## Signal Detection Guidelines

### When to Record an Observation

Record a signal when:

- The same behavioral pattern appears **at least 2 times** across different conversations (weight 1→2 upgrade)
- A behavior is **explicitly stated** by the user ("I prefer structured plans" → weight 3)
- The pattern is **clearly observable** without subjective interpretation
- The behavior represents a **natural preference**, not a forced adaptation

### When NOT to Record

Do not record when:

- The behavior is a one-off, isolated occurrence
- The behavior is clearly driven by external constraints (e.g., a work deadline forcing J-like behavior)
- The observation is based on subjective impression rather than concrete evidence
- The behavior is ambiguous and could fit either pole equally

### Cross-Framework Mapping Rules

When recording an observation that maps to both frameworks:

1. **Strong mapping signals** (E/I ↔ E, S/N ↔ O): Always record both mappings simultaneously. The same signal and weight apply to both frameworks.
2. **Partial mapping signals** (T/F ↔ A, J/P ↔ C): Record the MBTI mapping always. Record the Big Five mapping ONLY when the signal specifically involves the Big Five dimension's domain (cooperation/trust for A, organization/achievement for C). Mark partial mappings with "(partial)" — they get half weight in Big Five scoring.
3. **Framework-unique signals** (Neuroticism): Record only in the Big Five section. No MBTI mapping exists.

### Observation ID Assignment

Each observation receives a unique ID following the format `obs_XXX`:
- IDs are sequential integers starting from `obs_001`
- When adding a new observation, find the maximum existing ID and increment by 1
- If the profile has no observations yet, start with `obs_001`

---

## Cognitive Function-Level Signal Mapping (Deep Layer)

While dimension signals answer *what* pole the user prefers, function-level signals answer *how* the user operates — which cognitive mechanism is driving the behavior.

### When to Use Function-Level Signals

Record a function observation when the behavioral pattern clearly expresses one of the 8 cognitive functions with sufficient specificity that a dimension observation alone would miss the mechanism.

**Example**: User provides pros/cons lists — dimension signal is T (Thinking). But is it Ti (checking internal logical consistency) or Te (measuring against external effectiveness)? The dimension doesn't distinguish; the function does.

### Ni — Introverted Intuition (Convergent Pattern-Seeking)

| Pole | Weight | Signal Description | Axis | Example Context |
|------|--------|--------------------|------|-----------------|
| Ni | 2 | Expresses a "hunch" or "sense" about future direction | Ni-Se | "I have a feeling this trend will accelerate" |
| Ni | 2 | Converges multiple data points into one core insight | Ni-Se | "All of these different signals point to the same thing" |
| Ni | 1 | Describes a vivid long-term vision or outcome | Ni-Se | "I can see exactly where this will end up in 2 years" |
| Ni | 1 | Frustrated by over-detailed explanations; wants the pattern | Ni-Se | "Give me the big picture, not the steps" |

### Ne — Extraverted Intuition (Divergent Possibility-Seeking)

| Pole | Weight | Signal Description | Axis | Example Context |
|------|--------|--------------------|------|-----------------|
| Ne | 2 | Generates multiple alternative interpretations or approaches | Ne-Si | "It could mean A, or B, or maybe it's more like C" |
| Ne | 2 | Connects current topic to a completely different domain | Ne-Si | "This reminds me of how biology systems work..." |
| Ne | 1 | Spontaneously brainstorms without focusing on one idea | Ne-Si | "We could do X, or what about Y? And Z is also interesting..." |
| Ne | 1 | Resists being pinned to one explanation or plan | Ne-Si | "But let's not decide yet — there might be other angles" |

### Si — Introverted Sensing (Past-Referenced Detail)

| Pole | Weight | Signal Description | Axis | Example Context |
|------|--------|--------------------|------|-----------------|
| Si | 2 | Compares current situation to specific past experience | Ne-Si | "Last time we tried this, here's what happened..." |
| Si | 2 | Values consistency with how things have been done | Ne-Si | "This is the established process and it works" |
| Si | 1 | Remembers precise details from past conversations or events | Ne-Si | "You mentioned on March 15th that X was a concern" |
| Si | 1 | Discomfort when well-established routines are disrupted | Ne-Si | "Why are we changing the format? The old one was fine" |

### Se — Extraverted Sensing (Immediate Present Focus)

| Pole | Weight | Signal Description | Axis | Example Context |
|------|--------|--------------------|------|-----------------|
| Se | 2 | Notices concrete, immediate details others miss | Ni-Se | Points out typos, formatting, real-time observations |
| Se | 2 | Learns by doing, not by reading instructions | Ni-Se | "Let me just try it and see what happens" |
| Se | 1 | Responds quickly to changing environment or input | Ni-Se | Pivots approach based on new sensory information |
| Se | 1 | Enjoys hands-on, physical, or sensory-rich activities | Ni-Se | Describes appreciation for aesthetics, texture, physical experience |

### Ti — Introverted Thinking (Internal Logic System)

| Pole | Weight | Signal Description | Axis | Example Context |
|------|--------|--------------------|------|-----------------|
| Ti | 2 | Deconstructs arguments for logical consistency | Ti-Fe | "That doesn't follow because A and B contradict" |
| Ti | 2 | Wants to understand the underlying system before using it | Ti-Fe | "I need to know how this works internally, not just the steps" |
| Ti | 1 | Spots logical contradictions others don't notice | Ti-Fe | "If we accept premise X, then conclusion Y doesn't hold" |
| Ti | 1 | Prefers precision of language and definitions | Ti-Fe | "Let's define what we mean by 'good' before we proceed" |

### Te — Extraverted Thinking (External Efficiency System)

| Pole | Weight | Signal Description | Axis | Example Context |
|------|--------|--------------------|------|-----------------|
| Te | 2 | Creates systems, schedules, processes for efficiency | Fi-Te | "Let's set up a tracking sheet so we can measure progress" |
| Te | 2 | Makes decisions with available data rather than waiting | Fi-Te | "We have 80% of the info, let's decide and adjust" |
| Te | 1 | Measures output against objective external criteria | Fi-Te | "Industry standard is X, let's benchmark against that" |
| Te | 1 | Frustrated when process is inefficient or circular | Fi-Te | "This meeting could have been an email — let's be efficient" |

### Fi — Introverted Feeling (Personal Value Compass)

| Pole | Weight | Signal Description | Axis | Example Context |
|------|--------|--------------------|------|-----------------|
| Fi | 2 | Makes value-based decisions regardless of efficiency | Fi-Te | "I know this isn't the efficient option, but it's the right thing" |
| Fi | 2 | Resists being told what to value or believe | Fi-Te | "That goes against my principles, I can't support it" |
| Fi | 1 | Expresses strong personal identity through preferences | Fi-Te | "That's just not who I am — I need to be authentic" |
| Fi | 1 | Evaluates first by whether something feels right personally | Fi-Te | "Something about this doesn't sit well with me" |

### Fe — Extraverted Feeling (Group Harmony System)

| Pole | Weight | Signal Description | Axis | Example Context |
|------|--------|--------------------|------|-----------------|
| Fe | 2 | Checks in on others' emotional states naturally | Ti-Fe | "How is everyone feeling about this decision?" |
| Fe | 2 | Adjusts communication style based on audience | Ti-Fe | Uses different tone/words for different listeners |
| Fe | 1 | Feels discomfort when there's group tension or conflict | Ti-Fe | "There's some tension in the room, should we address it?" |
| Fe | 1 | Prioritizes group cohesion over individual preference | Ti-Fe | "Even though I prefer X, I'm okay with Y if it works for everyone" |

### Compound Function Pattern Signals

Beyond individual function observations, these compound patterns reveal the user's operating mode:

| Compound Pattern | Likely Axis | What It Reveals |
|-----------------|-------------|-----------------|
| Ni + Te (together) | Ni-Se + Fi-Te | INTJ-like: convergent vision + systematic execution |
| Ni + Fe (together) | Ni-Se + Ti-Fe | INFJ-like: convergent vision + people awareness |
| Ne + Ti (together) | Ne-Si + Ti-Fe | INTP-like: divergent exploration + logical system |
| Ne + Fi (together) | Ne-Si + Fi-Te | ENFP-like: divergent exploration + personal meaning |
| Si + Te (together) | Ne-Si + Fi-Te | ISTJ-like: past reference + reliable execution |
| Si + Fe (together) | Ne-Si + Ti-Fe | ISFJ-like: past reference + care for others |
| Se + Ti (together) | Ni-Se + Ti-Fe | ISTP-like: present-action + logical tinkering |
| Se + Fi (together) | Ni-Se + Fi-Te | ISFP-like: present-action + personal values |
| User shows both Ni AND Ne with similar frequency | Both axes | Ambidextrous perceiving — can both converge and diverge |
| User shows both Ti AND Te | Both axes | Can both analyze and execute — rare and powerful |
| User shows both Fi AND Fe | Both axes | Can both hold personal values AND adapt to group — mature emotional intelligence |

### Function Signal Integration Rules

When recording both a dimension observation AND a function observation from the same behavioral signal:

1. Use a dimension observation ID (obs_XXX) for the dimension-level record
2. Use a function observation ID (func_XXX) for the function-level record, referencing the dimension observation ID in a `source_obs_id` field
3. The dimension observation and function observation can have different weights — the surface behavior and the underlying mechanism may have different clarity levels
4. When 5+ function observations exist across any functions, switch the primary analysis mode from dimension-based to function-based type determination (function stack inference is more accurate than dimension scoring for type prediction)
