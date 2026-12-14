# Document Review Mode

Activate for a PDF, document, release notes, white paper, final version, or "check this document".

## Checklist

- **Privacy scan**: detect PII (names, companies, employment dates, salary hints, location details). Hard stop if any text implies job seeking, competitor information, or personal data leakage.
- **Tone consistency**: flag voice shifts, register mismatches, and formulaic phrasing. Check for AI patterns with `/write`'s rules.
- **Translation accuracy**: for paired documents, confirm terminology consistency. Do not rewrite the source language.
- **Rendering check**: placeholder text remaining (`Lorem ipsum`, `TODO`, `[TBD]`), style violations, font fallbacks, broken image links.

## Output

Same as the code review sign-off, but replace `verification:` with `privacy: clear / N issues found`.
