# MiMo Context Forge Brief

**Goal:** Prepare an agent brief for evaluating long-context MiMo workflows

## Executive summary

This brief collects the highest-signal source chunks for an AI agent. Each evidence block includes a stable citation ID and source path so downstream model outputs can be traced back to files.

## Recommended agent instructions

- Use the evidence blocks below before making assumptions.
- Cite chunk IDs when producing decisions, plans, or code changes.
- If the task needs broader context, load the cited source files first.
- For MiMo V2.5, pass the complete source bundle when the task benefits from the 1M-token window.

## Evidence pack

### 1. `ctx-110b2b9305` — product-brief.md

Score: `9.9635` · chunk index: `0`

> product brief mimo context forge helps agent builders prepare large project context for long-context models. the product is aimed at developers who work across multiple repositories meeting transcripts specs and operational notes. the first release should prove that a local deterministic pipeline can create useful context packs before adding a mimo api provider.

### 2. `ctx-ea706c329d` — architecture.md

Score: `8.0889` · chunk index: `0`

> architecture notes the pipeline has five stages loader chunker scorer composer and provider adapter. the provider adapter is optional for the local mvp but will later call mimo v2.5 for long-context reranking and synthesis. the output must include citations so an agent can verify claims before writing code or making plans.

### 3. `ctx-d773da3959` — roadmap.json

Score: `3.8248` · chunk index: `0`

> milestones local cli sample artifacts mimo provider multimodal notes agent adapters agent_tools hermes agent claude code cursor openclaw
