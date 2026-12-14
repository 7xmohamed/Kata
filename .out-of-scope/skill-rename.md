# Skill names stay

## Question

Should a skill be renamed or prefixed?

## Decision

No. Names stay short verbs: `think`, `design`, `check`, `hunt`, `write`, `learn`, `read`, `health`.

## Why

The names are the interface. Users type them, the resolver matches them, and the README explains them. A prefix or rename breaks muscle memory and installed commands without changing behavior. A collision with another installed skill is solved by trimming the installed set, not by renaming Kata's.

## Revisit when

A host reserves one of the names and provides no namespace.
