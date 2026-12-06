"""Worked example products, licences, changes, and classifications exercising the evidence cases."""

from __future__ import annotations

from cmc_spec.core import seed_strid
from cmc_spec.data.dosage_forms import DOSAGE_FORMS_BY_CODE
from cmc_spec.data.regulatory_authorities import REGULATORY_AUTHORITIES_BY_CODE
from cmc_spec.data.regulatory_frameworks import REGULATORY_FRAMEWORKS_BY_CODE
from cmc_spec.data.reporting_categories import REPORTING_CATEGORIES_BY_CODE
from cmc_spec.data.territories import TERRITORIES_BY_CODE
from cmc_spec.models.change import Change
from cmc_spec.models.change_classification import ChangeClassification, ClassificationStatus
from cmc_spec.models.dosage_form import DosageFormCode
from cmc_spec.models.marketing_authorisation import AuthorisationRoute, MarketingAuthorisation
from cmc_spec.models.product import Product
from cmc_spec.models.regulatory_authority import RegulatoryAuthorityCode
from cmc_spec.models.regulatory_framework import RegulatoryFrameworkCode
from cmc_spec.models.reporting_category import ReportingCategoryCode
from cmc_spec.models.territory import TerritoryCode

# --- Products ---

PROD_CARDIOFIX = Product(
    strid=seed_strid("product", "CARDIOFIX_10MG_TAB"),
    name="Cardiofix 10 mg Tablet",
    dosage_form_strid=DOSAGE_FORMS_BY_CODE[DosageFormCode.TABLET].strid,
)

PROD_GASTROEASE = Product(
    strid=seed_strid("product", "GASTROEASE_20MG_CAP"),
    name="Gastroease 20 mg Capsule",
    dosage_form_strid=DOSAGE_FORMS_BY_CODE[DosageFormCode.CAPSULE].strid,
)

PROD_ONCOMAB = Product(
    strid=seed_strid("product", "ONCOMAB_100MG_INJ"),
    name="OncoMab 100 mg/mL Solution for Injection",
    dosage_form_strid=DOSAGE_FORMS_BY_CODE[DosageFormCode.SOLUTION_FOR_INJECTION].strid,
)

PRODUCTS: tuple[Product, ...] = (PROD_CARDIOFIX, PROD_GASTROEASE, PROD_ONCOMAB)


# --- Marketing Authorisations ---

def _ma(
    key: str,
    product: Product,
    territory: TerritoryCode,
    authority: RegulatoryAuthorityCode,
    framework: RegulatoryFrameworkCode,
    route: AuthorisationRoute,
    licence_number: str,
) -> MarketingAuthorisation:
    return MarketingAuthorisation(
        strid=seed_strid("marketing_authorisation", key),
        product_strid=product.strid,
        territory_strid=TERRITORIES_BY_CODE[territory].strid,
        authority_strid=REGULATORY_AUTHORITIES_BY_CODE[authority].strid,
        framework_strid=REGULATORY_FRAMEWORKS_BY_CODE[framework].strid,
        route=route,
        licence_number=licence_number,
    )


MA_CARDIOFIX_US = _ma("CF_US", PROD_CARDIOFIX, TerritoryCode.US, RegulatoryAuthorityCode.US_FDA, RegulatoryFrameworkCode.US_FDA, AuthorisationRoute.NATIONAL, "NDA 214001")
MA_CARDIOFIX_EU = _ma("CF_EU", PROD_CARDIOFIX, TerritoryCode.EU_EEA, RegulatoryAuthorityCode.EU_EC_EMA, RegulatoryFrameworkCode.EU_VARIATIONS, AuthorisationRoute.CENTRALISED, "EU/1/24/1901/001")
MA_CARDIOFIX_GB = _ma("CF_GB", PROD_CARDIOFIX, TerritoryCode.GB, RegulatoryAuthorityCode.UK_MHRA, RegulatoryFrameworkCode.UK_MHRA, AuthorisationRoute.NATIONAL, "PL 12345/0001")
MA_CARDIOFIX_BR = _ma("CF_BR", PROD_CARDIOFIX, TerritoryCode.BR, RegulatoryAuthorityCode.BR_ANVISA, RegulatoryFrameworkCode.BR_SYNTHETIC, AuthorisationRoute.NATIONAL, "MS 1.0001.0010.001-1")
MA_CARDIOFIX_SG = _ma("CF_SG", PROD_CARDIOFIX, TerritoryCode.SG, RegulatoryAuthorityCode.SG_HSA, RegulatoryFrameworkCode.SG_HSA, AuthorisationRoute.NATIONAL, "SIN16001P")
MA_CARDIOFIX_KH = _ma("CF_KH", PROD_CARDIOFIX, TerritoryCode.KH, RegulatoryAuthorityCode.KH_DDF, RegulatoryFrameworkCode.KH_UNVERIFIED, AuthorisationRoute.NATIONAL, "CAM-N-0042-24")

MA_GASTROEASE_DE = _ma("GE_DE", PROD_GASTROEASE, TerritoryCode.DE, RegulatoryAuthorityCode.DE_BFARM, RegulatoryFrameworkCode.EU_VARIATIONS, AuthorisationRoute.DCP, "DE-H-2201-001-DC")
MA_GASTROEASE_FR = _ma("GE_FR", PROD_GASTROEASE, TerritoryCode.FR, RegulatoryAuthorityCode.FR_ANSM, RegulatoryFrameworkCode.EU_VARIATIONS, AuthorisationRoute.DCP, "NL 34009 301 001 2")
MA_GASTROEASE_CN = _ma("GE_CN", PROD_GASTROEASE, TerritoryCode.CN, RegulatoryAuthorityCode.CN_NMPA, RegulatoryFrameworkCode.CN_NMPA, AuthorisationRoute.NATIONAL, "H20240088")
MA_GASTROEASE_MX = _ma("GE_MX", PROD_GASTROEASE, TerritoryCode.MX, RegulatoryAuthorityCode.MX_COFEPRIS, RegulatoryFrameworkCode.MX_COFEPRIS, AuthorisationRoute.NATIONAL, "120M2024 SSA IV")
MA_GASTROEASE_MY = _ma("GE_MY", PROD_GASTROEASE, TerritoryCode.MY, RegulatoryAuthorityCode.MY_NPRA, RegulatoryFrameworkCode.MY_NPRA_MVG, AuthorisationRoute.NATIONAL, "MAL24010012AZ")
MA_GASTROEASE_PH = _ma("GE_PH", PROD_GASTROEASE, TerritoryCode.PH, RegulatoryAuthorityCode.PH_FDA, RegulatoryFrameworkCode.PH_FDA, AuthorisationRoute.NATIONAL, "DRP-14021")

MA_ONCOMAB_BR = _ma("OM_BR", PROD_ONCOMAB, TerritoryCode.BR, RegulatoryAuthorityCode.BR_ANVISA, RegulatoryFrameworkCode.BR_BIOLOGICAL, AuthorisationRoute.NATIONAL, "MS 1.0001.0099.001-9")
MA_ONCOMAB_AR = _ma("OM_AR", PROD_ONCOMAB, TerritoryCode.AR, RegulatoryAuthorityCode.AR_ANMAT, RegulatoryFrameworkCode.AR_BIOLOGICAL, AuthorisationRoute.NATIONAL, "Cert. 59801")
MA_ONCOMAB_CH = _ma("OM_CH", PROD_ONCOMAB, TerritoryCode.CH, RegulatoryAuthorityCode.CH_SWISSMEDIC, RegulatoryFrameworkCode.CH_SWISSMEDIC, AuthorisationRoute.NATIONAL, "69120")
MA_ONCOMAB_ZA = _ma("OM_ZA", PROD_ONCOMAB, TerritoryCode.ZA, RegulatoryAuthorityCode.ZA_SAHPRA, RegulatoryFrameworkCode.ZA_SAHPRA, AuthorisationRoute.NATIONAL, "56/26.1/0112")
MA_ONCOMAB_SA = _ma("OM_SA", PROD_ONCOMAB, TerritoryCode.SA, RegulatoryAuthorityCode.SA_SFDA, RegulatoryFrameworkCode.SA_SFDA, AuthorisationRoute.NATIONAL, "24-881-001")
MA_ONCOMAB_ID = _ma("OM_ID", PROD_ONCOMAB, TerritoryCode.ID, RegulatoryAuthorityCode.ID_BPOM, RegulatoryFrameworkCode.ID_BPOM, AuthorisationRoute.NATIONAL, "DKI2410000143A1")
MA_ONCOMAB_VN = _ma("OM_VN", PROD_ONCOMAB, TerritoryCode.VN, RegulatoryAuthorityCode.VN_DAV, RegulatoryFrameworkCode.VN_DAV, AuthorisationRoute.NATIONAL, "QLSP-1201-24")
MA_ONCOMAB_TL = _ma("OM_TL", PROD_ONCOMAB, TerritoryCode.TL, RegulatoryAuthorityCode.TL_DNFM, RegulatoryFrameworkCode.TL_UNVERIFIED, AuthorisationRoute.NATIONAL, "TL-REG-0019")

MARKETING_AUTHORISATIONS: tuple[MarketingAuthorisation, ...] = (
    MA_CARDIOFIX_US, MA_CARDIOFIX_EU, MA_CARDIOFIX_GB, MA_CARDIOFIX_BR, MA_CARDIOFIX_SG, MA_CARDIOFIX_KH,
    MA_GASTROEASE_DE, MA_GASTROEASE_FR, MA_GASTROEASE_CN, MA_GASTROEASE_MX, MA_GASTROEASE_MY, MA_GASTROEASE_PH,
    MA_ONCOMAB_BR, MA_ONCOMAB_AR, MA_ONCOMAB_CH, MA_ONCOMAB_ZA, MA_ONCOMAB_SA, MA_ONCOMAB_ID, MA_ONCOMAB_VN, MA_ONCOMAB_TL,
)


# --- Changes ---

CHG_API_SITE = Change(
    strid=seed_strid("change", "CHG_CARDIOFIX_API_SITE"),
    summary="Add secondary active pharmaceutical ingredient manufacturing site for Cardiofix",
    product_strids={PROD_CARDIOFIX.strid},
)

CHG_EU_BLISTER = Change(
    strid=seed_strid("change", "CHG_GASTROEASE_BLISTER"),
    summary="Add qualified PVC/PVDC blister foil supplier for Gastroease capsule lines",
    product_strids={PROD_GASTROEASE.strid},
)

CHG_BIO_FILTER = Change(
    strid=seed_strid("change", "CHG_ONCOMAB_FILTER"),
    summary="Introduce novel sterilising-grade filter membrane in OncoMab aseptic filling",
    product_strids={PROD_ONCOMAB.strid},
)

CHANGES: tuple[Change, ...] = (CHG_API_SITE, CHG_EU_BLISTER, CHG_BIO_FILTER)


# --- Change Classifications ---

def _cc(
    key: str,
    change: Change,
    ma: MarketingAuthorisation,
    status: ClassificationStatus,
    category: ReportingCategoryCode | None = None,
    rationale: str = "",
) -> ChangeClassification:
    return ChangeClassification(
        strid=seed_strid("change_classification", key),
        change_strid=change.strid,
        authorisation_strid=ma.strid,
        status=status,
        reporting_category_strid=None if category is None else REPORTING_CATEGORIES_BY_CODE[category].strid,
        rationale=rationale,
    )


CHANGE_CLASSIFICATIONS: tuple[ChangeClassification, ...] = (
    # Change 1: Cardiofix API site (EU Centralised vs UK vs US vs BR Synthetic vs SG vs unverified KH)
    _cc("CF_US", CHG_API_SITE, MA_CARDIOFIX_US, ClassificationStatus.CONFIRMED, ReportingCategoryCode.US_CBE_30, "Secondary API site with identical route/specs per FDA SUPAC/Changes guidance."),
    _cc("CF_EU", CHG_API_SITE, MA_CARDIOFIX_EU, ClassificationStatus.CONFIRMED, ReportingCategoryCode.EU_IA, "Covers all EU27 + EEA (incl. DE, FR, NO) via one Centralised EU MA; bundled in annual Type IA update."),
    _cc("CF_GB", CHG_API_SITE, MA_CARDIOFIX_GB, ClassificationStatus.CONFIRMED, ReportingCategoryCode.UK_IA, "Pre-2025 UK Type IA rule applies independently of EU 2024/1701 annual-update mandate."),
    _cc("CF_BR", CHG_API_SITE, MA_CARDIOFIX_BR, ClassificationStatus.CONFIRMED, ReportingCategoryCode.BR_SYN_II_PROT, "RDC 73/2016 synthetic drug immediate implementation with electronic petition."),
    _cc("CF_SG", CHG_API_SITE, MA_CARDIOFIX_SG, ClassificationStatus.CONFIRMED, ReportingCategoryCode.SG_MIV_2_NOTIFICATION, "HSA MIV-2 notification with 40-working-day standstill."),
    _cc("CF_KH", CHG_API_SITE, MA_CARDIOFIX_KH, ClassificationStatus.UNVERIFIED_FRAMEWORK, None, "Cambodia DDF AVG adoption not established in E4 primary sources; awaiting local RA confirmation."),
    # Change 2: Gastroease blister supplier (EU DCP DE/FR without NO, CN, MX, MY, PH not applicable)
    _cc("GE_DE", CHG_EU_BLISTER, MA_GASTROEASE_DE, ClassificationStatus.CONFIRMED, ReportingCategoryCode.EU_IB, "DCP Reference Member State BfArM Type IB variation."),
    _cc("GE_FR", CHG_EU_BLISTER, MA_GASTROEASE_FR, ClassificationStatus.CONFIRMED, ReportingCategoryCode.EU_IB, "DCP Concerned Member State ANSM Type IB variation."),
    _cc("GE_CN", CHG_EU_BLISTER, MA_GASTROEASE_CN, ClassificationStatus.CONFIRMED, ReportingCategoryCode.CN_REC, "Moderate packaging change; record-filing (Bei'an) handled at Provincial MPA."),
    _cc("GE_MX", CHG_EU_BLISTER, MA_GASTROEASE_MX, ClassificationStatus.CONFIRMED, ReportingCategoryCode.MX_MCRS_MODERADA, "Affects primary packaging; MCRS moderada amendment to registro sanitario."),
    _cc("GE_MY", CHG_EU_BLISTER, MA_GASTROEASE_MY, ClassificationStatus.CONFIRMED, ReportingCategoryCode.MY_MIV_PA_TELL_AND_DO, "NPRA MVG MiV-PA* eligible for Tell & Do implementation."),
    _cc("GE_PH", CHG_EU_BLISTER, MA_GASTROEASE_PH, ClassificationStatus.NOT_APPLICABLE, None, "Philippines registration uses HDPE bottle presentation only; blister foil change does not apply."),
    # Change 3: OncoMab novel filter (BR Biologic, AR Biologic unverified, CH awaiting advice, ZA/SA/ID/VN, TL unverified)
    _cc("OM_BR", CHG_BIO_FILTER, MA_ONCOMAB_BR, ClassificationStatus.CONFIRMED, ReportingCategoryCode.BR_BIO_MAIOR, "RDC 913/2024 biological product major quality change."),
    _cc("OM_AR", CHG_BIO_FILTER, MA_ONCOMAB_AR, ClassificationStatus.UNVERIFIED_FRAMEWORK, None, "Disp. ANMAT 4351/2026 risk tiers for biologicals not yet extracted into reference catalogue."),
    _cc("OM_CH", CHG_BIO_FILTER, MA_ONCOMAB_CH, ClassificationStatus.AWAITING_ADVICE, None, "Novel filter membrane not explicitly listed in Annex 7 TPLRO; Swissmedic classification inquiry required."),
    _cc("OM_ZA", CHG_BIO_FILTER, MA_ONCOMAB_ZA, ClassificationStatus.CONFIRMED, ReportingCategoryCode.ZA_II, "SAHPRA Type II major quality variation."),
    _cc("OM_SA", CHG_BIO_FILTER, MA_ONCOMAB_SA, ClassificationStatus.CONFIRMED, ReportingCategoryCode.SA_II, "SFDA Type II major variation."),
    _cc("OM_ID", CHG_BIO_FILTER, MA_ONCOMAB_ID, ClassificationStatus.CONFIRMED, ReportingCategoryCode.ID_VARIASI_MAJOR, "BPOM PerBPOM 24/2017 Variasi Major."),
    _cc("OM_VN", CHG_BIO_FILTER, MA_ONCOMAB_VN, ClassificationStatus.CONFIRMED, ReportingCategoryCode.VN_MAV, "DAV Circular 12/2025 Major Variation."),
    _cc("OM_TL", CHG_BIO_FILTER, MA_ONCOMAB_TL, ClassificationStatus.UNVERIFIED_FRAMEWORK, None, "Timor-Leste DNFM variation framework not established in E4 primary sources."),
)
