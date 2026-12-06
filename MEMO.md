# Architecture & Scoping Memo (v1)

## Core Concepts & Why

The evidence groups markets for research convenience (`LATAM`, `ASEAN`), reuses labels (`IA`, `IB`, `II`) across incompatible legal regimes, and mixes filing categories with mechanisms (`CP`, `PACMP`, `RELIANCE`) and inquiries (`ART5`, `Z`). To classify changes accurately with minimal schema, v1 separates **where a product is licensed** from **who regulates it**, **which legal rules govern it**, and **what category is recorded**:

- **Territory vs. research clusters:** `LATAM` and `ASEAN` are decomposed into sovereign countries (`E4`: nobody files with `ACCSQ-PPWG`). `EU_EEA` is modeled as a supranational `Territory` with `covered_territory_strids` pointing to `DE`, `FR`, and `NO`, so one Centralised MA covers all member/EEA states without duplicate country assessments, while `MRP`/`DCP`/`NATIONAL` licences attach directly to `DE`, `FR`, or `NO`.
- **Framework-scoped categories:** `ReportingCategory` belongs to a `RegulatoryFramework` rather than a `Territory` or global label, keeping EU `IA` (post-2024/1701) distinct from UK `IA` (pre-Brexit 2013 rules), Swissmedic, SFDA, and SAHPRA, and allowing Brazil and Argentina to separate Synthetic from Biological frameworks. Every category maps to a normalized `RegulatoryModel` for global impact roll-up.
- **Primary-source fidelity (`E4` over `E2`):** Singapore seeds its 6 `HSA` codes from `E4` (absent from `E3`). Cambodia, Lao PDR, Myanmar, and Timor-Leste (omitted in `E2`) are marked `UNVERIFIED` with zero guessed categories, as is Argentina's `Disp. 4351/2026` biological framework (`AR-BIO-RISK` placeholder in `E2`) until tiers are extracted.
- **No non-category clutter:** Downgrade protocols (`CP`, `PACMP`, `RELIANCE`), renewals (`MX-PRORROGA`), and inquiry codes (`ART5`, `Z`, `OTHER`) are excluded from `ReportingCategory`; unforeseen changes use `ClassificationStatus.AWAITING_ADVICE`.

## v1 Data Model (6 New Entities + Existing `DosageForm`, `Product`, `Change`)

| Entity | Kind | Key Fields & Joins | Story Trace |
|---|---|---|---|
| `Territory` | `@reference_data` | `code`, `name`, `covered_territory_strids` | Stories 1, 5 |
| `RegulatoryAuthority` | `@reference_data` | `code`, `name`, `territory_strid` | Stories 2, 4, 7 |
| `RegulatoryFramework` | `@reference_data` | `code`, `name`, `territory_strids`, `status` (`VERIFIED`/`UNVERIFIED`) | Stories 2, 3, 4, 6 |
| `ReportingCategory` | `@reference_data` | `code`, `framework_strid`, `local_code`, `name`, `regulatory_model` | Stories 3, 6, 7 |
| `MarketingAuthorisation` | `DataModel` | `product_strid`, `territory_strid`, `authority_strid`, `framework_strid`, `route`, `licence_number` | Stories 4, 5, 6 |
| `ChangeClassification` | `DataModel` | `change_strid`, `authorisation_strid`, `status`, `reporting_category_strid`, `rationale` | Stories 5, 6, 7 |

## Deliberate v1 Cuts

| Omitted Edge Case | How v1 Copes | Trigger to Model Properly |
|---|---|---|
| Modifiers (`CP`, `PACMP`, `SAHPRA RELIANCE`) | User selects the downgraded `ReportingCategory` and cites the protocol/RRA in `rationale`. | Automated rule-based category suggestion or RRA dependency gating. |
| China Provincial MPA routing (`CN_REC`) | Licence links to `CN_NMPA`; `CN_REC` description notes provincial *Bei'an* filing. | Post-classification filing-plan routing (v2). |
| EU `MRP`/`DCP` RMS–CMS & mandatory worksharing | Separate national `MarketingAuthorisation` rows share `EU_VARIATIONS` and `MRP`/`DCP` route. | Dossier bundling & submission planning (out of v1 scope). |
| CH–LI customs union & unseeded 24 EU / 2 EEA states | Only the 24 in-scope territories are seeded; CH/LI overlap does not affect scope. | Customer holds a Liechtenstein or additional EU member-state national MA. |
| Product modality (`CHEMICAL` vs. `BIOLOGICAL`) on `Product` | `framework_strid` is chosen on `MarketingAuthorisation` so starter `Product` stays intact. | Auto-defaulting framework on licence creation or cross-product modality validation. |

## Open Questions & Decision Owners

1. **Unverified ASEAN categories (`KH`, `LA`, `MM`, `TL`) & low-confidence `BN`:** Confirm whether primary national guidelines establish AVG `MaV`/`MiV-PA`/`MiV-N` before flipping `status` to `VERIFIED`. *Owner: Regulatory Intelligence Lead.*
2. **Biologics gaps (`AR Disp. 4351/2026`, `MY NPRA DRGD`, `MX` biologics subcategories):** Supply exact risk-tier category codes and `RegulatoryModel` mappings. *Owner: Regulatory Intelligence Lead + LATAM/APAC Affiliate RA.*
3. **Evidence reconciliations:** Confirm whether `US PQS-NOFILE` belongs in user picklists (`E3` vs. `E2`), whether `UK`/`CH` `EXT` and `SAHPRA CV` map to `REGISTRATION`/`PRIOR_APPROVAL`, and canonical `IA_IN` vs. `IAIN` / `PH` `MaV-PH1/2` labels. *Owner: Regulatory Intelligence Lead + Product Manager.*
4. **Licence register ingestion:** Decide whether `MarketingAuthorisation` rows are synced from customer RIM systems or maintained manually in v1. *Owner: Product Manager + Engineering Lead.*
