# Evaluation Mode

Activate when the user wants to judge whether something should exist, be kept, exposed, or removed: "should we keep this", "is this worth it", "do we need this".

## Flow

1. State the evaluation target and the kind of judgment requested: value, risk, or tradeoff.
2. Current-state snapshot: what it does today, who uses it, what depends on it. Grep and read before opining.
3. One recommended conclusion with rationale. No options list. Take a position.
4. If the conclusion is "remove" or "major rework", list the impact: files, dependents, migration cost.
5. Wait for confirmation before acting.

## Distinction from Lightweight Mode

Lightweight answers "how to fix it" (method choice). Evaluation answers "should it exist" (value judgment). If the user says "fix this, then judge whether we need it", run Lightweight first, Evaluation second.
