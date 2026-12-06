# User Journey & Requirements (`STORIES.md`)

## 1. Scope & Canonical Vocabulary

- **In scope:** Modeling where `Product`s are licensed and how those places relate (`Territory`), who regulates them (`RegulatoryAuthority`), the rule sets (`RegulatoryFramework`) and `ReportingCategory` tiers a change can fall into, each product's active `MarketingAuthorisation`s, and the classification recorded for each product in each licensed place on a `Change`'s impact assessment (`ChangeClassification`).
- **Out of scope:** Everything after the category is decided—regulatory strategy beyond classification, dossier authoring, filing/submission tracking, health-authority review clocks, approvals, and manufacturing implementation.

Each concept has one name across `STORIES.md`, `cmc_spec/`, and `MEMO.md`:

| Concept | Kind | Role in v1 |
|---|---|---|
| `Territory` | `@reference_data` | A sovereign country/territory or supranational area (`EU_EEA`) where a product can be licensed or covered. |
| `RegulatoryAuthority` | `@reference_data` | An agency that grants/oversees a `MarketingAuthorisation` and receives filings in a `Territory`. |
| `RegulatoryFramework` | `@reference_data` | A governing post-approval change rule set (e.g., EU Variations, UK post-Brexit rules, Brazil RDC 73/2016 vs. RDC 913/2024, Singapore HSA). |
| `FrameworkStatus` | `StrEnum` | Verification state of a `RegulatoryFramework` (`VERIFIED`, `UNVERIFIED`). |
| `ReportingCategory` | `@reference_data` | A concrete filing/reporting tier within a `RegulatoryFramework` (e.g., US `PAS`, EU `IB`, Singapore `MIV-2-NOTIFICATION`). |
| `RegulatoryModel` | `StrEnum` | Cross-jurisdiction action behavior of a `ReportingCategory` (`PRIOR_APPROVAL`, `NOTIFY_THEN_WAIT`, `NOTIFY_AT_IMPLEMENTATION`, `DO_AND_DOCUMENT`, `PQS_NO_FILING`, `REGISTRATION`). |
| `MarketingAuthorisation` | `DataModel` | A customer's active product registration, overseen by a `RegulatoryAuthority` (which determines its `Territory`) under a `RegulatoryFramework` and `AuthorisationRoute`. |
| `AuthorisationRoute` | `StrEnum` | Procedural route granting a `MarketingAuthorisation` (`CENTRALISED`, `MRP`, `DCP`, `NATIONAL`). |
| `ChangeClassification` | `DataModel` | One assessment line on a `Change` for one `MarketingAuthorisation`, recording `ClassificationStatus`, optional `ReportingCategory`, and `rationale`. |
| `ClassificationStatus` | `StrEnum` | Assessment state on a `ChangeClassification` (`PENDING`, `CONFIRMED`, `AWAITING_ADVICE`, `NOT_APPLICABLE`). |

---

## 2. How a Regulatory Affairs Team Runs a Change Impact Assessment Today

### Actors
- **Change Owner (Manufacturing / MS&T / QA):** Initiates a `Change` (e.g., alternate API supplier, secondary packaging site transfer, tighter analytical spec) and identifies touched `Product`s. Needs to know which markets block implementation pending prior approval.
- **Global CMC Regulatory Lead:** Owns the end-to-end impact assessment across all markets where each touched `Product` is licensed, coordinates local inputs, and signs off the global classification summary.
- **Affiliate / Regional RA Specialist:** Confirms local regulatory nuances (e.g., Singapore standstill vs. do-and-tell, Brazil synthetic vs. biological decree, China provincial vs. central NMPA, or whether an unverified market requires direct agency/local confirmation).
- **Regulatory Intelligence Maintainer:** Curates governed reference data (`Territory`, `RegulatoryAuthority`, `RegulatoryFramework`, `ReportingCategory`).

### End-to-End Workflow
1. **Change trigger:** Change Owner opens a `Change` and links affected `Product`s (`Change.product_strids`).
2. **Footprint discovery ("Where are we licensed?"):** Global CMC Lead queries the register to find every active `MarketingAuthorisation` for each touched `Product`.
   - For Europe, they distinguish a `CENTRALISED` `MarketingAuthorisation` (`EU_EEA`, one EC/EMA `MarketingAuthorisation` covering all 27 EU + 3 EEA states including Germany, France, and Norway) from `MRP`, `DCP`, and `NATIONAL` `MarketingAuthorisation`s held per member state (e.g., BfArM in Germany, ANSM in France).
   - Regional research labels (`LATAM`, `ASEAN`) are never licensing places: filings happen nationally with ANVISA, COFEPRIS, ANMAT, HSA, NPRA, BPOM, FDA Philippines, Thai FDA, DAV, BDMCA, etc.
3. **Framework & category resolution:** For each impacted `MarketingAuthorisation`, the Global CMC Lead / Affiliate RA checks the governing `RegulatoryFramework` (accounting for modality splits like Brazil synthetic vs. biological and rule divergence like EU 2024/1701 vs. UK pre-Brexit rules) and evaluates technical impact against that framework's `ReportingCategory` list.
4. **Recording classifications & exceptions:**
   - Standard cases receive a `CONFIRMED` classification with a `ReportingCategory` from that `MarketingAuthorisation`'s framework and a short `rationale`.
   - Unlisted/unforeseen changes requiring regulator classification advice (e.g., EU Article 5, SAHPRA Z-code, Swissmedic unlisted changes) are recorded as `AWAITING_ADVICE` rather than forced into a guess.
   - Markets whose primary-source framework/categories are not yet established (e.g., Cambodia, Lao PDR, Myanmar, Timor-Leste per `E4`; Argentina biologicals under Disp. 4351/2026 until categories are extracted) remain `PENDING` and are surfaced as unverified-framework blockers derived from `RegulatoryFramework.status == UNVERIFIED`.
   - `MarketingAuthorisation`s unaffected by the technical scope of the change (e.g., EU-only secondary packaging site not registered on the US NDA) are recorded as `NOT_APPLICABLE`.
5. **Global impact roll-up:** Global CMC Lead summarizes all `ChangeClassification`s by normalized `RegulatoryModel` so Manufacturing knows immediately which markets block shipping (`PRIOR_APPROVAL`, `REGISTRATION`), require a standstill (`NOTIFY_THEN_WAIT`), allow immediate implementation (`NOTIFY_AT_IMPLEMENTATION`, `DO_AND_DOCUMENT`, `PQS_NO_FILING`), or remain unresolved (`PENDING`—including `UNVERIFIED` frameworks—and `AWAITING_ADVICE`).

### Where It Goes Wrong Today
- **Missed or double-counted European coverage:** Teams forget Norway (EEA) is covered by an EU `CENTRALISED` `MarketingAuthorisation`, or mistakenly spawn 30 separate country assessments for a single `CENTRALISED` `MarketingAuthorisation`.
- **Conflating research groupings with authorities:** Spreadsheets list `"ASEAN"` or `"LATAM"` as a market, hiding that Brazil, Mexico, and Argentina have completely different authorities and categories, and that Singapore does not use ASEAN AVG codes.
- **Label collision across countries:** Seeing `"IA"` or `"IB"` in EU, UK, Switzerland, Saudi Arabia, and South Africa leads teams to treat them as interchangeable, missing EU 2024/1701 vs. UK 2013 divergence.
- **Wrong modality rule set:** Applying synthetic rules in Brazil (`RDC 73/2016`) to a biological product (`RDC 913/2024`).
- **False certainty on unverified countries:** Secondary trackers fill in `MaV/MiV-PA/MiV-N` for Cambodia, Laos, or Myanmar with low confidence, masking gaps that primary sources haven't established.
- **Confusing modifiers with categories:** Mixing Comparability Protocols (`CP`), `PACMP`, `RELIANCE`, or registration renewals (`MX-PRORROGA`) into the same list as actual reporting categories.

---

## 3. User Stories & Acceptance Criteria

### Story 1 — Maintain Territories and Supranational Coverage
**As a** Regulatory Intelligence Maintainer,  
**I want** to store every in-scope country/territory and define which member territories a supranational territory (`EU_EEA`) covers,  
**so that** downstream users never confuse research clusters (`LATAM`, `ASEAN`) with real licensing places while EU `CENTRALISED` coverage resolves accurately.

**Acceptance Criteria:**
- Each `Territory` has a unique governed `code` (`TerritoryCode`), human-readable `name`, and `covered_territory_strids` (empty for national territories; containing covered EU/EEA member `Territory` strids for `EU_EEA`).
- `LATAM` and `ASEAN` do not exist as `Territory` rows; Brazil (`BR`), Mexico (`MX`), Argentina (`AR`), and all 11 ASEAN member states exist as individual `Territory` rows.
- Given `EU_EEA.covered_territory_strids` contains `DE`, `FR`, and `NO`, querying coverage for `DE`, `FR`, or `NO` detects coverage by an `EU_EEA` record without creating duplicate country rows for `EU_EEA`.
- Attempting to include an unknown field or mutate a frozen `@reference_data` `Territory` fails Pydantic validation.

---

### Story 2 — Model Authorities and Governing Regulatory Frameworks
**As a** Regulatory Intelligence Maintainer,  
**I want** each `RegulatoryAuthority` tied to its `Territory` and each `RegulatoryFramework` tied to its applicable `Territory`(s) and verification status,  
**so that** teams know who regulates each place and whether primary sources establish its category list.

**Acceptance Criteria:**
- Each `RegulatoryAuthority` has a unique `code`, `name`, and `territory_strid` pointing to a valid `Territory` (e.g., `EU_EC_EMA` → `EU_EEA`, `DE_BFARM` → `DE`, `FR_ANSM` → `FR`, `NO_DMP` → `NO`, `SG_HSA` → `SG`, `BR_ANVISA` → `BR`).
- `ACCSQ-PPWG` (ASEAN working group) is not modeled as a `RegulatoryAuthority` that grants `MarketingAuthorisation`s or receives filings.
- Each `RegulatoryFramework` has a unique `code`, `name`, `territory_strids` (1+ `Territory` refs—e.g., `EU_VARIATIONS` covers `EU_EEA`, `DE`, `FR`, `NO`), and `status` (`FrameworkStatus`: `VERIFIED` or `UNVERIFIED`).
- Frameworks whose primary-source categories are not established in the evidence (`KH`, `LA`, `MM`, `TL` per `E4`, and `AR_BIOLOGICAL` Disp. 4351/2026) have `status = UNVERIFIED`.

---

### Story 3 — Define Framework-Scoped Reporting Categories & Normalized Action Tiers
**As a** Regulatory Intelligence Maintainer,  
**I want** every `ReportingCategory` scoped to a single `RegulatoryFramework` with its local code, name, and normalized `RegulatoryModel`,  
**so that** identically named labels (`IA`, `IB`, `II`) across EU, UK, Switzerland, Saudi Arabia, and South Africa stay legally distinct while still rolling up globally.

**Acceptance Criteria:**
- Each `ReportingCategory` has a unique `code` (`ReportingCategoryCode`), `framework_strid`, `local_code` (as printed by the regulator, e.g. `"IA"`, `"PAS"`, `"MIV-2-NOTIFICATION"`), `name`, and `regulatory_model` (`RegulatoryModel`: `PRIOR_APPROVAL`, `NOTIFY_THEN_WAIT`, `NOTIFY_AT_IMPLEMENTATION`, `DO_AND_DOCUMENT`, `PQS_NO_FILING`, `REGISTRATION`).
- `EU` `IA` and `UK` `IA` are distinct `ReportingCategory` records with distinct `strid`s pointing to `EU_VARIATIONS` and `UK_MHRA` respectively.
- `SG_HSA` includes the 6 primary-source HSA categories from `E4` (`MAV-1`, `MAV-2`, `MIV-1`, `MIV-2-NOTIFICATION`, `MIV-2-DO-AND-TELL`, `NO-NOTIFICATION`).
- Non-category submission mechanisms (`CP`, `PACMP`, `RELIANCE`), inquiry placeholders (`ART5`, `Z`, `OTHER`), renewals (`MX-PRORROGA`), and framework names (`AR-BIO-4351-2026`) are submission/inquiry mechanisms or non-category entries rather than filing categories, so they are excluded from `ReportingCategoryCode` and the seed data.
- Any `ReportingCategory` referencing a `RegulatoryFramework` with `status = UNVERIFIED` fails `cmc_spec.checks.validate_reference_data` (no guessed categories for unverified frameworks).

---

### Story 4 — Register Each Product's `MarketingAuthorisation`s
**As a** Global CMC Regulatory Lead,  
**I want** to maintain each `Product`'s active `MarketingAuthorisation`s with authority, governing framework, `route`, and `licence_number`,  
**so that** the system maintains an accurate footprint per product without duplicating derivable territory fields.

**Acceptance Criteria:**
- A `MarketingAuthorisation` references `product_strid` (`ProductRef`), `authority_strid` (`RegulatoryAuthorityRef`), `framework_strid` (`RegulatoryFrameworkRef`), `route` (`AuthorisationRoute`), and `licence_number` (non-empty `str`); its `Territory` is derived via `authority_strid` → `RegulatoryAuthority.territory_strid`.
- Reviewers read `licence_number` to distinguish multiple `MarketingAuthorisation`s held for the same `Product` and `RegulatoryAuthority`, and read `route` to tell `CENTRALISED` EU registrations apart from `MRP`, `DCP`, and `NATIONAL` procedures.
- `cmc_spec.checks.validate_authorisations` fails if the authority's `territory_strid` is not in the referenced `RegulatoryFramework.territory_strids` (e.g., cannot pair `US_FDA` with `BR_SYNTHETIC`).
- `cmc_spec.checks.validate_authorisations` fails if `route == CENTRALISED` for an authority whose `Territory` has empty `covered_territory_strids` (e.g., `US_FDA` or `DE_BFARM` cannot use `CENTRALISED`; `EU_EC_EMA` can).
- A synthetic product and a biological product in Brazil can each hold a `MarketingAuthorisation` under `BR_ANVISA` pointing to `BR_SYNTHETIC` and `BR_BIOLOGICAL` respectively.

---

### Story 5 — Scope a Change's Impacted `MarketingAuthorisation`s (Including EU Coverage Resolution)
**As a** Global CMC Regulatory Lead,  
**I want** to identify every `MarketingAuthorisation` requiring assessment for a `Change` and resolve whether a given country is covered directly or via a supranational `MarketingAuthorisation`,  
**so that** no market is missed and EU `CENTRALISED` `MarketingAuthorisation`s are assessed once rather than duplicated per member state.

**Acceptance Criteria:**
- Given a `Change` with `product_strids`, the set of in-scope `MarketingAuthorisation`s equals all active `MarketingAuthorisation`s whose `product_strid` is in `Change.product_strids`.
- If `Product A` holds one `CENTRALISED` `MarketingAuthorisation` in `EU_EEA` (read via `route`), one `ChangeClassification` is created for that `EU_EEA` `MarketingAuthorisation`, and `cmc_spec.checks.authorisations_covering_territory` for `DE`, `FR`, or `NO` resolves to that `EU_EEA` `MarketingAuthorisation`.
- If `Product B` holds `NATIONAL` or `DCP`/`MRP` `MarketingAuthorisation`s in `DE` (`DE_BFARM`) and `FR` (`FR_ANSM`), separate `ChangeClassification`s are created for `DE` and `FR`, and `NO` returns no covering `MarketingAuthorisation`.

---

### Story 6 — Record and Validate a Classification per Impacted `MarketingAuthorisation`
**As a** Global CMC Regulatory Lead or Affiliate RA Specialist,  
**I want** to record a `ChangeClassification` for each impacted `MarketingAuthorisation` on a `Change`,  
**so that** every market ends with an explicit, framework-valid decision or documented exception.

**Acceptance Criteria:**
- Each `ChangeClassification` references `change_strid` (`ChangeRef`), `authorisation_strid` (`MarketingAuthorisationRef`), `status` (`ClassificationStatus`: `PENDING`, `CONFIRMED`, `AWAITING_ADVICE`, `NOT_APPLICABLE`), optional `reporting_category_strid` (`ReportingCategoryRef | None`), and `rationale` (`str`).
- When `status == CONFIRMED`, `reporting_category_strid` is required by `ChangeClassification` model validation, and `cmc_spec.checks.validate_classifications` enforces that it belongs to the `MarketingAuthorisation`'s `framework_strid` and that the framework has `status == VERIFIED`.
- When `status != CONFIRMED`, `reporting_category_strid` must be `None` (enforced by `ChangeClassification` model validation).
- For `MarketingAuthorisation`s under an `UNVERIFIED` framework (e.g., Cambodia, Timor-Leste, or Argentina biologics), `CONFIRMED` is rejected by `cmc_spec.checks.validate_classifications`; the line stays `PENDING` (or `NOT_APPLICABLE` if the change doesn't touch that `MarketingAuthorisation`).
- Unforeseen changes requiring regulator classification inquiry (e.g., EU Article 5, SAHPRA Z-code) are recorded as `AWAITING_ADVICE`, and reviewers read `rationale` across `CONFIRMED`, `AWAITING_ADVICE`, and `NOT_APPLICABLE` lines to audit the guideline, inquiry, protocol/reliance basis, or exclusion reason.

---

### Story 7 — Roll Up Global Impact by Normalized Regulatory Action
**As a** Change Owner (Manufacturing / QA) or Global CMC Lead,  
**I want** to group all `ChangeClassification`s on a `Change` by `ReportingCategory.regulatory_model` and unresolved status,  
**so that** I can immediately see which markets block implementation until prior approval vs. allow immediate/annual reporting vs. remain blocked on missing decisions.

**Acceptance Criteria:**
- Every `CONFIRMED` `ChangeClassification` resolves via `reporting_category_strid` → `ReportingCategory.regulatory_model` (`PRIOR_APPROVAL`, `REGISTRATION`, `NOTIFY_THEN_WAIT`, `NOTIFY_AT_IMPLEMENTATION`, `DO_AND_DOCUMENT`, `PQS_NO_FILING`) without duplicating `regulatory_model` on `ChangeClassification`.
- `cmc_spec.checks.rollup_change_impact` surfaces `PENDING` (computing `PENDING_UNVERIFIED_FRAMEWORK` when `RegulatoryFramework.status == UNVERIFIED`) and `AWAITING_ADVICE` lines as unresolved gates rather than silently treating them as non-blocking.
- A change classified across `EU` `IA` (`DO_AND_DOCUMENT`), `US` `CBE-30` (`NOTIFY_THEN_WAIT`), `SG` `MIV-2-NOTIFICATION` (`NOTIFY_THEN_WAIT`), `BR` `BR-SYN-II-PROT` (`NOTIFY_AT_IMPLEMENTATION`), `UK` `IA` (`DO_AND_DOCUMENT`), and `KH` (`PENDING` on an `UNVERIFIED` framework) returns exact counts grouped by normalized `RegulatoryModel` and unresolved status (`NOTIFY_THEN_WAIT: 2`, `DO_AND_DOCUMENT: 2`, `NOTIFY_AT_IMPLEMENTATION: 1`, `PENDING_UNVERIFIED_FRAMEWORK: 1`).
