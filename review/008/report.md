# Review 008 Report (German Modules 1-9: Translation and Terminology)

## How I Worked

1. **Branch setup:** Fast-forwarded local `main` to `origin/main` (`0a374ef`) and created branch `ag/008-review`.
2. **Full read & EN/DE parity check:** Read all nine German modules in `review/008/modules/` and `review/008/objectives.md`, and ran Python checks against `review/008/source_en/` covering heading counts, table row counts, bullet counts, numbers, dates, API versions (`V2`/`V3`), `Sie` vs `du` formality, em dashes, `%` spacing, cross-module terminology consistency, and closing `Abgedeckte Prüfungsinhalte` alignment with `objectives.md`.
3. **Microsoft Learn `de-de` verification:** Fetched 27 live HTTP 200 `learn.microsoft.com/de-de/` documentation pages (plus verified `en-us` pages for AI Builder credits and HTTP trigger licensing) to check official German UI labels, privileges, role names, triggers, actions, test methods, evaluation results, and deprecation notices.
4. **Copied-text check:** Scanned 8-gram overlap across all nine German modules against 34 cached `learn.microsoft.com/de-de/` pages.

No source files (`modules/`, `source_en/`, or `objectives.md`) were modified.

## Findings Summary

Validated with `python tools/check_findings.py review/008/findings.jsonl`: **17 finding(s), 0 error(s)** (`critical`: 2, `major`: 5, `minor`: 10).

| Severity | Type | Count | Affected Modules |
|---|---|---|---|
| `critical` | `exam_version` | 2 | Day 5 (Power Apps Vibe retirement), Day 7 (cloud flow Copilot retirements) |
| `major` | `wrong_mapping` | 5 | Day 3 (`Teilen` vs `Freigeben`; `Basic User` vs `Einfacher Benutzer`), Day 6 (`Beim Löschen eines Elements`), Day 7 (`Select`, `Html-Tabelle erstellen`), Day 9 (`Satisfaction`/`Use` mixed English) |
| `minor` | `exam_version` | 5 | Day 2 (low-code plug-ins / Functions), Day 3 (unmanaged dev envs), Day 4 (3-screen caveat), Day 6 (AI Builder credits Nov 1, 2026), Day 8 (MCP Streamable/SSE) |
| `minor` | `clarity` | 3 | Day 3 (`Übergeordnet: Untergeordneter Konzernmandant` note; review summary FLS label sync), Day 7 (HTTP trigger/action Premium tier) |
| `minor` | `style` | 2 | Day 4 (`Anforderungsagent`/`Datenagent`/`Lösungs-Agent` hyphenation), Day 9/2/3 (`%` spacing) |

## Structural Parity, Formality, Exam Scope, and Copied Text

- **EN vs DE structure parity:** **Exact 1:1 match across all 9 modules** (headings, table rows, bullet counts, numbers, dates, and `V2`/`V3` labels all match verbatim).
- **Formality (`Sie`):** **0** informal `du`/`dein`/`dich`/`dir` slips across all 9 modules.
- **Em dashes:** **0** em dashes across all 9 German modules.
- **Closing `Abgedeckte Prüfungsinhalte` vs `objectives.md`:** **9/9 exact verbatim matches** (including Microsoft's own `de-de` study-guide quirks such as `"Grundlegende"` in 3.2 and `"Agents"` in 5.1/5.2).
- **8-gram copied-text check (34 cached `de-de` Learn pages):** Only **2 benign hits** (Day 3 link text `"wie der zugriff auf einen datensatz bestimmt wird"` and Day 6 trigger name `"wenn ein element oder eine datei geändert wird"`). No copied prose.

## Notable Verified `de-de` Labels (NOT Errors)

Verifying directly against `learn.microsoft.com/de-de/` prevented several false positives:
- `Übergeordnet: Untergeordneter Konzernmandant` and `Nichts` appear verbatim in `de-de/power-platform/admin/security-roles-privileges` (flagged only as a minor `clarity` note to help learners connect `Konzernmandant` to `Unternehmenseinheit`).
- `Lesen, Demaskierte lesen, Update, Erstellen` match `de-de/power-platform/admin/field-level-security` verbatim.
- `Speichern und Öffnen der App` matches `de-de/power-apps/maker/canvas-apps/ai-conversations-create-app` verbatim.
- `Schnellsuche`, `Erweiterte Suche`, `Zugeordnet`, `Suche` match `de-de/power-apps/maker/model-driven-apps/create-edit-views` verbatim.
- `Starten und auf Genehmigung warten`, `Genehmigen/Ablehnen` (`Jeder muss genehmigen`, `Zuerst antworten`), `Wenn eine neue E-Mail eintrifft (V3)`, `Senden einer E-Mail (V2)`, `Wenn eine neue Antwort übermittelt wird`, `Abrufen von Antwortdetails`, `Dokumente verarbeiten`, `Einen Flow manuell auslösen`, and `Einen Schritt hinzufügen` all match `de-de` Learn.
- All 8 Copilot Studio evaluation method names (`Antwortqualität`, `Inhaltssicherheit`, `Bedeutungsübereinstimmung`, `Textübereinstimmung`, `Exakte Übereinstimmung`, `Schlüsselwortabgleich`, `Toolverwendung`, `Benutzerdefiniert`), all 4 result labels (`Bestanden`, `Nicht bestanden`, `Ungültig`, `Fehler`), and all 3 auth options (`Mit Microsoft authentifizieren`, `Keine Authentifizierung`, `Manuell authentifizieren`) match `de-de` Learn verbatim.

## Per-Module Verdict

- **Module 1 (`Day1`):** Faithful translation, natural formal German, labels accurate (minor style note: `"Power Platform"` wording and gender style are clean and consistent with the rest). **Pass.**
- **Module 2 (`Day2`):** Faithful translation and natural German; Dataverse table types, views, forms, data types, and business rule scopes match `de-de` Learn. Minor: update `Low-Code-Plug-In (Vorschau)` note for Functions in Dataverse (`exam_version`) and add a space before `20%`. **Pass with minor updates.**
- **Module 3 (`Day3`):** Faithful translation and natural German. Fix two `major` `wrong_mapping` items (`Teilen` -> `Freigeben`; provide `Einfacher Benutzer` and other German role names alongside English), plus minor updates for unmanaged developer environments, parenthetical clarity on `Untergeordneter Konzernmandant`, FLS review-summary label sync, lowercase `Power Platform administrator` (cosmetic), and `15%` spacing. **Needs terminology fixes.**
- **Module 4 (`Day4`):** Faithful translation and natural German. Minor: align the three-screen canvas app caveat with Day 5 (`exam_version`) and unify hyphenation of `Anforderungsagent` / `Datenagent` / `Lösungs-Agent`. **Pass with minor updates.**
- **Module 5 (`Day5`):** Faithful translation, natural German, and accurate `de-de` labels (`Speichern und Öffnen der App`, `Mit Daten beginnen`). **Critical:** add the Power Apps Vibe retirement notice (both DE and EN). **Needs critical update.**
- **Module 6 (`Day6`):** Faithful translation and natural German. Fix one `major` `wrong_mapping` (`Beim Löschen eines Elements` -> `Wenn ein Element gelöscht wird`); minor notes: AI Builder seeded credits ended November 1, 2026 (`AI Builder-Gutschriften` on `de-de` Learn), and note approval types use an en-dash (`–`) rather than a comma on `de-de` Learn. **Needs terminology fix.**
- **Module 7 (`Day7`):** Faithful translation and natural German. **Critical:** add the November 30, 2026 cloud flow Copilot retirements and replacement Power Automate plugin (both DE and EN). Fix one `major` `wrong_mapping` (`Select` -> `Auswählen (Select)` and `Html-Tabelle erstellen` -> `HTML-Tabelle erstellen`). Minor: mark HTTP trigger/action as Premium; optionally add the 500-character prompt limit for desktop flow Copilot. **Needs critical and terminology updates.**
- **Module 8 (`Day8`):** Faithful translation, natural German, and accurate `de-de` Copilot Studio terminology (`Agenten`, `MCP-Onboarding-Assistent`, auth options). Minor: note Streamable transport (SSE no longer supported after August 2025). **Pass with minor update.**
- **Module 9 (`Day9`):** Faithful translation and natural German; evaluation methods, results, and `Bot Transcript Viewer` admin-only grant match `de-de` Learn. Fix one `major` `wrong_mapping` (`Satisfaction (Zufriedenheit)` / `Use (Nutzung)` -> `Zufriedenheit` / `Nutzung`, and keep `Monitor-Seite` clear), and fix `%` spacing (`70%`, `10%`, `20%`, `88%`, `80%`, `92%`). **Needs terminology fix.**

## What Could Not Be Checked

- **Unavailable `de-de` slugs (HTTP 404):** `power-automate/use-data-operations` (replaced by `power-automate/data-operations`, HTTP 200), `power-apps/maker/model-driven-apps/model-driven-form-types`, `power-apps/maker/data-platform/types-of-forms`, `power-platform/admin/security-score-overview`, `power-automate/flow-checker`, and `power-platform/admin/create-users-assign-security-roles`.
- **Action/control labels not listed on a single `de-de` page:** Individual German Power Automate control labels (`Bereich`, `Beenden`, `Switch`, `Ausführen bis`, `Auf jedes anwenden`) and `JSON analysieren` were not all present verbatim in `de-de/power-automate/data-operations` or `use-expressions-in-conditions`; they are not flagged without a direct `de-de` primary-source mismatch.
- **Live product UI:** Verified against `learn.microsoft.com/de-de/` documentation rather than a live German-locale Power Platform tenant (so slight differences between Microsoft's machine-translated Learn pages and live German UI strings are possible, e.g., `Überwachen` vs `Monitor-Seite`).
