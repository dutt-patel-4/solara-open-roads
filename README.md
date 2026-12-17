# SOLARA: OPEN ROADS

An original browser-based open-world driving and vehicle-building prototype.

## Project status

This repository stores the SOLARA source and runs a build/security verification workflow. **It does not publish the game.** No hosting or deployment action is configured. Public release will happen only after the owner explicitly says to publish.

## Source archive

The complete project source and documentation are stored as six Base64 text segments in `.source-bundle/`. GitHub Actions reconstructs the archive and verifies it against `SOLARA-SOURCE.sha256` before extraction.

## Build verification

The `SOLARA build verification (no deployment)` workflow:
1. Reconstructs and SHA-256 verifies the source archive.
2. Installs the pinned application dependencies.
3. Runs `npm audit`.
4. Builds the static browser application.
5. Checks that the main, privacy and licence pages exist.
6. Saves the built site as a temporary GitHub Actions artifact for review.

There is deliberately no GitHub Pages deployment, deployment token, publish job or automatic public hosting step.

## Privacy by default

The prototype does not require player accounts or logins. It does not include analytics, advertising, online chat, payments, camera, microphone or precise-location collection. Player progress is saved locally in the browser; local saves are tied to the same browser profile and website origin and are not cloud backups.

## Source and legal notes

The project uses original code-generated game geometry and vehicle visuals. Dependency licence notices and an asset-provenance register are included in the source archive. This is not a legal guarantee or a trademark clearance. Review the included privacy, security and licensing documentation before any public release.

## Pre-alpha limitations

A successful build is not the same as a completed gameplay QA pass. Vehicle handling, browser compatibility, performance, accessibility, save recovery and legal compliance must be tested before calling the game production-ready.
