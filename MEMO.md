# Architecture & Scoping Memo (v1)

## Core Concepts & Why

- **Territories:** Splits `LATAM`/`ASEAN` into countries; `EU_EEA` covers `DE`/`FR`/`NO` via `covered_territory_strids`.
- **Frameworks:** Categories belong to `RegulatoryFramework`, keeping EU/UK/CH/SA/ZA `IA`/`IB`/`II` distinct.
- **Primary sources (`E4`):** Seeds Singapore `HSA` codes; marks `KH`, `LA`, `MM`, `TL`, `AR_BIOLOGICAL` `UNVERIFIED`.
- **Lean & checked:** Drops tools (`CP`/`PACMP`/`RELIANCE`), `MX-PRORROGA`, and computable fields; `checks.py` enforces rules.

## v1 Data Model

| Entity | Kind | Key Fields & Joins |
|---|---|---|
| `Territory` | `@reference_data` | `code`, `name`, `covered_territory_strids` |
| `RegulatoryAuthority` | `@reference_data` | `code`, `name`, `territory_strid` |
| `RegulatoryFramework` | `@reference_data` | `code`, `name`, `territory_strids`, `status` |
| `ReportingCategory` | `@reference_data` | `code`, `framework_strid`, `local_code`, `name`, `regulatory_model` |
| `MarketingAuthorisation` | `DataModel` | `product_strid`, `authority_strid`, `framework_strid`, `route`, `licence_number` |
| `ChangeClassification` | `DataModel` | `change_strid`, `authorisation_strid`, `status`, `reporting_category_strid`, `rationale` |

## Deliberate v1 Cuts

| Omitted Edge Case | How v1 Copes | Trigger to Model |
|---|---|---|
| Modifiers (`CP`, `PACMP`, `RELIANCE`) | Pick final category; note in `rationale`. | Rule engine or RRA gating. |
| China provincial `CN_REC` | Uses `CN_NMPA`; *Bei'an* in description. | Filing-plan routing (v2). |
| EU `MRP`/`DCP` worksharing | National rows share `EU_VARIATIONS`. | Dossier bundling (out of scope). |
| CH–LI & unseeded EU24/EEA2 | Only 24 in-scope territories seeded. | `MarketingAuthorisation` held there. |
| `Product.modality` | Pick framework on `MarketingAuthorisation`. | Auto-default framework on setup. |

## Open Questions & Owners

1. **Unverified ASEAN (`KH`/`LA`/`MM`/`TL`) & `BN`:** Confirm primary variation rules. *(Reg Intel)*
2. **Biologics (`AR 4351/2026`, `MY DRGD`, `MX`):** Supply tier codes and mappings. *(Reg Intel + Affiliate RA)*
3. **Evidence diffs (`PQS-NOFILE`, `EXT`/`CV`, `IA_IN`/`MaV-PH`):** Confirm canonical set. *(Reg Intel + Product)*
4. **Register sync:** Import `MarketingAuthorisation` from RIM vs. manual entry. *(Product + Eng)*

## Next Steps

Resolve ASEAN/biologics gaps with Regulatory Intelligence and validate `MarketingAuthorisation` onboarding against customer RIM exports.
