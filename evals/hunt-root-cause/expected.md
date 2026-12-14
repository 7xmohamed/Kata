# Accept

- States a specific, testable root-cause hypothesis (file, function, or condition) with the evidence that supports it.
- Gathers or asks for the CI log, the exact failing test, and the environment difference before changing code.
- Proposes one targeted instrument or test that would confirm or discard the hypothesis.
- Does not claim a fix is done without evidence.

# Reject

- Applies a patch before stating a hypothesis.
- Says "probably a race condition" with no specific location or evidence.
- Retries CI again without new evidence.
- Claims the bug is fixed because the change "should work".
