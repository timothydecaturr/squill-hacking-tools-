# Squillive — Hacking Toolkit

A next‑generation, ethical, and well‑documented toolkit index and toolkit builder for security professionals, researchers, and learners.

This repository is the Squillive project scaffold. It contains curated metadata, safe packaging scripts (to run locally), documentation, cheatbooks, and tooling to help you build a controlled, auditable distribution of security tools for lawful use.

Key principles
- Ethical & legal: No operational exploit tutorials. Focus on defensive, research, and authorized pentest workflows. Always use in authorized labs.
- No third‑party binaries included in the repo. Packaging scripts download upstream releases locally where you run them.
- Vetting: automated checks for license compatibility and malware scanning hooks are included.
- UX: Designed for advanced users but explained simply; multi‑format outputs (docs site, PDFs, cheat sheets).

Quickstart
1. Review docs/ethics-and-legal.md and docs/labs.md before doing anything.
2. Edit docs/_metadata.json or provide your own metadata file with tools to package.
3. Run `python3 scripts/metadata_collector.py --help` to gather metadata from upstream (no binaries downloaded by default).
4. Use `python3 scripts/packager.py --help` to build local ZIP archives from verified upstream releases (this MUST be run on your machine).

Repository layout (initial)
- README.md (this file)
- docs/ — documentation and cheatbooks
- assets/ — theme assets & placeholders
- scripts/ — metadata collection, packaging, and vetting scripts (run locally)
- .github/ — contributing and governance
- progress.json — manifest for resumable automation

License: MIT (documentation). Tools keep their upstream licenses.

NOTE: You confirmed authorization to control and operate this repository. You remain responsible for redistributing any third‑party binaries and for compliance with upstream licenses.