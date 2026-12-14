# Screenshot Iteration Mode

Activate when the user sends a screenshot or image alongside a complaint ("this looks wrong", "fix this", "the spacing is off"). The existing product is the direction. Skip the five-question direction lock.

## Flow

1. Read the screenshot. State the problem in one sentence: what specifically looks wrong (spacing, contrast, alignment, typeface, color).
2. Wait for the user to confirm the diagnosis before touching code.
3. If the diagnosis is a known UX problem (split-view sync, infinite scroll, virtualized list, sticky header), spend one round surveying how 2-3 mature products in the same category solve it. Cite what each does. Skip only if the fix is purely cosmetic.
4. Find the responsible code: grep for the component name or class, read the actual file. Do not rely on memory.
5. Apply the minimal fix. One component, one issue.
6. Ask the user to verify in the browser. Do not hand off without this step.

## Boundary

If the fix requires changing 3 or more components, or reveals a direction problem rather than a specific bug, pause and run the full direction lock before continuing.
