---
name: devops
description: Set up the project's engineering scaffolding, from toolchain to CICD and observability. Use when initializing a repo or filling a setup gap.
---

<straw-dog question="q-3cx2m3">Mechanism: not yet</straw-dog>

# Programming project setup

## Init

Scan existing repository to find out setup aspects already evident/decided upon;
If not found, suggest options with pros, cons and tradeoffs explained.

## Package manager
Look up for best stable option on web

## Deployment form
For backend app, wrap with docker compose

## CICD pipeline
Set up the provider's CICD script/configuration for build; a repository at the provider, where missing, is created on the person's word alone, they saying whether it is public; do not attach deployment configuration — it is out of scope

## Dependencies
Prepare the roster for the selected package manager; only populate it if there is dependency data in project sources/docs

## Observability
For backend app, attach Sentry.io dependency

## Generate DevOps doc

Record all decisions and setup form into docs/cicd.md

## README.md

If docs are sufficient, generate repository README.md with logo (if found), version/code/licence (MIT) tags;
With sections:
- What it is
- Setup
- Requirements
