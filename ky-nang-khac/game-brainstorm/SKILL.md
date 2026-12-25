---
name: game-brainstorm
description: "Standalone game-concept brainstorm usable in any folder — asks a few questions, proposes 3 concepts, helps pick one, writes a one-page brief. Use for 'game ideas', 'new concept', 'game jam idea'."
argument-hint: "[theme or constraint, optional]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, WebSearch, AskUserQuestion
---

# Game Brainstorm (standalone)

Works in any folder; needs no project files. Reply in the user's language.

1. **Ask (max 3 questions, one AskUserQuestion call):** platform/engine, session length and solo scope, genres or games they love. Use the argument as a theme if given.
2. **Propose 3 distinct concepts.** Each: one-line hook, core loop (what the player does every 30 seconds), the player fantasy, why it is fun, biggest risk, scope (S/M/L for one developer).
3. **Recommend one** and say why in two sentences. Let the user pick, merge, or reject all.
4. **Pin down the chosen concept:** 3 design pillars, MVP feature list (5-7 items), explicit out-of-scope list.
5. **Write the brief** to `game-brief.md` in the current folder (ask "May I write this to game-brief.md?" first). Sections: Hook, Pillars, Core Loop, MVP Features, Out of Scope, Risks, Next Steps.
6. **Next steps:** if the folder is a Claude Code Game Studios project (has `.claude/skills/brainstorm`), mention `/brainstorm` and `/setup-engine`; otherwise suggest copying `C:\StudioTemplate`.
