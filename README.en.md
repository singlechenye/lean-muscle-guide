# Lean Muscle Guide

[中文主页](README.md) · [Evidence base](references/evidence.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

**Lean Muscle Guide** is a Chinese-language, evidence-cited Agent Skill for busy office workers who want a leaner, stronger physique without sacrificing health. It treats appearance as a secondary goal and health as a constraint.

> **Not medical advice.** This repository provides general educational and planning information only. It is not a medical device, diagnostic tool, or substitute for a qualified clinician, registered dietitian, or rehabilitation professional. AI output can be wrong; check the evidence base and primary sources before acting.

## What it covers

- Minimum-dose resistance training with time and budget constraints;
- Protein targets, practical food choices, takeaway/convenience-store decisions, and nutrition adequacy;
- Cardiorespiratory fitness, sleep, sedentary behaviour, and mental-health guardrails;
- REDs / low energy availability warning signs and clear referral boundaries;
- Long-term healthspan as a time horizon, without biological-age testing or anti-aging supplement stacks.

## Repository layout

```text
SKILL.md                  # skill entry point; repo root is the skill folder
references/               # evidence, training, nutrition, office-worker, tracking, health, longevity
scripts/validate.py       # structure and citation consistency check (stdlib only)
README.md / README.en.md  # Chinese home page and this English overview
CONTRIBUTING.md, CHANGELOG.md, LICENSE
```

## Quick start

```bash
git clone https://github.com/singlechenye/lean-muscle-guide.git
```

Make the repository folder available to an Agent Skills-compatible client, keeping `SKILL.md` next to `references/`. Skill directories differ by client; follow that client's own documentation and do not overwrite unrelated skills.

## Compatibility and safety

The core guidance is Markdown and can be read by any compatible agent. The original `SKILL.md` keeps its authoring host's `allowed-tools` names and `/workspace` path convention; reminder, record-keeping, and online-document features depend on that host and may need mapping to equivalent tools elsewhere. No MCP server, reminder backend, image model, or telemetry is bundled.

The skill requires explicit consent before storing a profile, creating recurring reminders, or creating a tracking document. Do not commit real health data, photos, lab results, or credentials to this repository.

## Validation and license

Run `python scripts/validate.py` to check the skill metadata, internal reference paths, and evidence-number consistency. This is a structural check, not independent medical peer review.

Released under the [MIT License](LICENSE). Cited publications remain the property of their respective authors and publishers.
