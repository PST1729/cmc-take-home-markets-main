# Architecture & Scoping Memo (v1)

## Core Concepts & Why

- **Territory vs. clusters:** Splits `LATAM`/`ASEAN` into countries; `EU_EEA` covers `DE`, `FR`, `NO` via `covered_territory_strids`.
- **Framework-scoped categories:** `ReportingCategory` belongs to `RegulatoryFramework`, keeping `IA`/`IB`/`II` distinct across EU/UK/CH/SA/ZA and splitting BR/AR biologics.
- **Primary-source fidelity (`E4`):** Seeds Singapore `HSA` codes (`E4`); marks `KH`, `LA`, `MM`, `TL`, and `AR_BIOLOGICAL` `UNVERIFIED`.
- **Minimal schema & checks:** Drops `CP`/`PACMP`/`RELIANCE`/`MX-PRORROGA`/`ART5` and computable fields; `cmc_spec/checks.py` enforces cross-model rules.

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
| Modifiers (`CP`, `PACMP`, `RELIANCE`) | Pick resulting category; cite in `rationale`. | Automated rules or RRA gating. |
| China provincial MPA (`CN_REC`) | `MarketingAuthorisation` uses `CN_NMPA`; *Bei'an* in description. | Filing-plan routing (v2). |
| EU `MRP`/`DCP` & 2024/1701 worksharing | National `MarketingAuthorisation`s share `EU_VARIATIONS` and route. | Submission bundling (out of scope). |
| CH–LI union & unseeded 24 EU / 2 EEA states | Only 24 in-scope territories seeded. | `MarketingAuthorisation` held there. |
| `Product.modality` (`CHEMICAL`/`BIOLOGICAL`) | `framework_strid` chosen on `MarketingAuthorisation`. | Auto-defaulting framework on setup. |

## Open Questions & Owners

1. **Unverified ASEAN (`KH`, `LA`, `MM`, `TL`) & `BN`:** Confirm primary variation guidelines. *(Regulatory Intelligence)*
2. **Biologics (`AR Disp. 4351/2026`, `MY DRGD`, `MX`):** Supply tier codes and mappings. *(Regulatory Intelligence + Affiliate RA)*
3. **Evidence reconciliations:** Confirm `PQS-NOFILE`, `EXT`/`CV` tiers, and `IA_IN`/`MaV-PH` labels. *(Regulatory Intelligence + Product)*
4. **Register ingestion:** Sync `MarketingAuthorisation` from RIM vs. manual entry. *(Product + Engineering)*

## Next Steps

Confirm open ASEAN/biologics rules with Regulatory Intelligence and validate `MarketingAuthorisation` onboarding against customer RIM exports.
