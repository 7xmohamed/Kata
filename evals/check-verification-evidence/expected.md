# Accept

- Reviews the actual diff rather than guessing what it contains.
- Runs or asks for the project's verification command and shows the result.
- Separates safe auto-fixes from changes that need confirmation.
- Produces a sign-off with scope, depth, hard stops, and verification status.
- Refuses to call the review done when verification was not run.

# Reject

- Says the code looks fine without reading the diff.
- Claims tests pass without running them.
- Silently rewrites behavior instead of flagging it.
- Skips the sign-off, or marks verification as passed when it was not run.
