# Hermes Adaptation Notes

This skill was ported from WorkBuddy's `dynamic-mbti-assessment` and adapted for Hermes Agent.

## Tool Mapping

| WorkBuddy | Hermes |
|-----------|--------|
| `.workbuddy/mbti-profile.json` | `$SKILL_DIR/mbti-profile.json` |
| `.workbuddy/mbti-report.html` | `$SKILL_DIR/mbti-report.html` |
| `.workbuddy/skills/...` | `$SKILL_DIR/scripts/...` |
| Read tool | `read_file` |
| Write tool | `write_file` |
| Bash with `<managed_python_path>` | `terminal("python ...")` |
| AskUserQuestion | `clarify` |
| present_files | Provide file path to user |

## Profile Location

`$SKILL_DIR/mbti-profile.json` — persists across sessions, accumulates observations over time. Resolves to the skill installation directory under Hermes.
