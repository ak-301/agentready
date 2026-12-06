# Plugin Design (future WordPress)

**Status:** Design notes only — Stage 12 did not ship a plugin

## Goal

Install AgentReady beside an existing WordPress site without redesigning the human theme.

## Required properties

1. Zero default visual change to human pages
2. Adapter boundary to business SoR (booking plugin tables / APIs)
3. Control-plane registration separate from theme templates
4. Soft failure if control plane unreachable

## Out of Stage 12

Implementation, marketplace listing, installer UX.
