# Architecture & Scoping Memo (v1)

## Core Concepts & Why

- **Territory vs. clusters:** Decomposes `LATAM` and `ASEAN` into sovereign territories (`E4`: nobody files with `ACCSQ-PPWG`); `EU_EEA` lists `covered_territory_strids` (`DE`, `FR`, `NO`) so Centralised MAs resolve coverage without duplicate assessments.
- **Framework-scoped categories:** `ReportingCategory` belongs to a `RegulatoryFramework`, keeping `IA`/`IB`/`II` distinct across EU, UK, CH, SA, and ZA, splitting Brazil/Argentina synthetic vs. biological schemes, and normalizing to `RegulatoryModel`.
- **Primary-source fidelity (`E4` over `E2`):** Seeds Singapore's 6 `HSA` codes from `E4` (absent from `E3`) and marks `KH`, `LA`, `MM`, `TL` (omitted in `E2`), and `AR_BIOLOGICAL` (`Disp. 4351/2026`) `UNVERIFIED` with zero guessed categories.
- **Minimal fields & cross-model checks:** Excludes downgrade tools (`CP`, `PACMP`, `RELIANCE`), renewals (`MX-PRORROGA`), and inquiries (`ART5`, `Z`, `OTHER`). Territory derives from `authority_strid`, unverified blocks derive from `RegulatoryFramework.status`, and `cmc_spec/checks.py` enforces cross-model rules.

## v1 Data Model

| Entity | Kind | Key Fields & Joins |
|---|---|---|
| `Territory` | `@reference_data` | `code`, `name`, `covered_territory_strids` |
| `RegulatoryAuthority` | `@reference_data` | `code`, `name`, `territory_strid` |
| `RegulatoryFramework` | `@reference_data` | `code`, `name`, `territory_strids`, `status` (`VERIFIED`/`UNVERIFIED`) |
| `ReportingCategory` | `@reference_data` | `code`, `framework_strid`, `local_code`, `name`, `regulatory_model` |
| `MarketingAuthorisation` | `DataModel` | `product_strid`, `authority_strid`, `framework_strid`, `route`, `licence_number` |
| `ChangeClassification` | `DataModel` | `change_strid`, `authorisation_strid`, `status`, `reporting_category_strid`, `rationale` |

## Deliberate v1 Cuts

| Omitted Edge Case | How v1 Copes | Trigger to Model |
|---|---|---|
| Modifiers (`CP`, `PACMP`, `RELIANCE`) | Pick resulting category; cite basis in `rationale`. | Automated classification or RRA dependency gating. |
| China provincial MPA (`CN_REC`) | Licence uses `CN_NMPA`; description notes *Bei'an*. | Post-classification filing routing (v2). |
| EU `MRP`/`DCP` & 2024/1701 worksharing | National MAs share `EU_VARIATIONS` and route. | Submission bundling (out of scope). |
| CH–LI union & unseeded 24 EU / 2 EEA states | Only the 24 in-scope territories are seeded. | Customer holds a national MA there. |
| `Product.modality` (`CHEMICAL`/`BIOLOGICAL`) | `framework_strid` chosen on `MarketingAuthorisation`. | Auto-defaulting framework on licence creation. |

## Open Questions & Owners

1. **Unverified ASEAN (`KH`, `LA`, `MM`, `TL`) & `BN`:** Confirm AVG adoption in primary texts. *(Regulatory Intelligence)*
2. **Biologics gaps (`AR Disp. 4351/2026`, `MY DRGD`, `MX`):** Supply tier codes and `RegulatoryModel` mappings. *(Regulatory Intelligence + Affiliate RA)*
3. **Evidence reconciliations:** Confirm `US PQS-NOFILE` picklist use, `UK`/`CH` `EXT` and `SAHPRA CV` mapping, and `IA_IN`/`MaV-PH1/2` labels. *(Regulatory Intelligence + Product)*
4. **Licence register ingestion:** Sync `MarketingAuthorisation` from RIM exports vs. manual entry. *(Product + Engineering)*

## Next Steps

Resolve the open ASEAN/biologics gaps with Regulatory Intelligence, validate `MarketingAuthorisation` onboarding against customer RIM exports, and add an optional `Product` modality default if needed.
