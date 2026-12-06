"""Cross-model validation checks, territory coverage resolution, and global impact roll-up."""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence

from cmc_spec.core import Strid
from cmc_spec.models.change import Change
from cmc_spec.models.change_classification import ChangeClassification, ClassificationStatus
from cmc_spec.models.marketing_authorisation import AuthorisationRoute, MarketingAuthorisation
from cmc_spec.models.product import Product
from cmc_spec.models.regulatory_authority import RegulatoryAuthority
from cmc_spec.models.regulatory_framework import FrameworkStatus, RegulatoryFramework
from cmc_spec.models.reporting_category import RegulatoryModel, ReportingCategory
from cmc_spec.models.territory import Territory


def validate_reference_data(
    territories: Sequence[Territory],
    authorities: Sequence[RegulatoryAuthority],
    frameworks: Sequence[RegulatoryFramework],
    categories: Sequence[ReportingCategory],
) -> None:
    """Validate referential integrity and framework status rules across seeded reference data."""
    t_by_id = {t.strid: t for t in territories}
    if len(t_by_id) != len(territories) or len({t.code for t in territories}) != len(territories):
        raise ValueError("Duplicate Territory strid or code.")
    for t in territories:
        if t.strid in t.covered_territory_strids:
            raise ValueError(f"Territory {t.code} cannot cover itself.")
        if not (t.covered_territory_strids <= t_by_id.keys()):
            raise ValueError(f"Territory {t.code} references unknown covered territory.")

    if len({a.strid for a in authorities}) != len(authorities) or len({a.code for a in authorities}) != len(authorities):
        raise ValueError("Duplicate RegulatoryAuthority strid or code.")
    for a in authorities:
        if a.territory_strid not in t_by_id:
            raise ValueError(f"Authority {a.code} references unknown territory.")

    fw_by_id = {f.strid: f for f in frameworks}
    if len(fw_by_id) != len(frameworks) or len({f.code for f in frameworks}) != len(frameworks):
        raise ValueError("Duplicate RegulatoryFramework strid or code.")
    for f in frameworks:
        if not (f.territory_strids <= t_by_id.keys()):
            raise ValueError(f"Framework {f.code} references unknown territory.")

    if len({c.strid for c in categories}) != len(categories) or len({c.code for c in categories}) != len(categories):
        raise ValueError("Duplicate ReportingCategory strid or code.")
    for c in categories:
        fw = fw_by_id.get(c.framework_strid)
        if fw is None:
            raise ValueError(f"Category {c.code} references unknown framework.")
        if fw.status != FrameworkStatus.VERIFIED:
            raise ValueError(f"Category {c.code} cannot belong to UNVERIFIED framework {fw.code}.")


def validate_authorisations(
    authorisations: Sequence[MarketingAuthorisation],
    products: Sequence[Product],
    territories: Sequence[Territory],
    authorities: Sequence[RegulatoryAuthority],
    frameworks: Sequence[RegulatoryFramework],
) -> None:
    """Validate MarketingAuthorisation references, territory-framework match, and route rules."""
    p_ids = {p.strid for p in products}
    t_by_id = {t.strid: t for t in territories}
    a_by_id = {a.strid: a for a in authorities}
    fw_by_id = {f.strid: f for f in frameworks}

    for ma in authorisations:
        if ma.product_strid not in p_ids:
            raise ValueError(f"Authorisation {ma.licence_number} references unknown product.")
        auth = a_by_id.get(ma.authority_strid)
        fw = fw_by_id.get(ma.framework_strid)
        if auth is None or fw is None:
            raise ValueError(f"Authorisation {ma.licence_number} references unknown authority or framework.")
        if auth.territory_strid not in fw.territory_strids:
            raise ValueError(f"Framework {fw.code} does not govern authority {auth.code}'s territory.")
        if ma.route == AuthorisationRoute.CENTRALISED and not t_by_id[auth.territory_strid].covered_territory_strids:
            raise ValueError(f"CENTRALISED route requires a supranational territory, got {auth.code}.")


def validate_classifications(
    classifications: Sequence[ChangeClassification],
    changes: Sequence[Change],
    authorisations: Sequence[MarketingAuthorisation],
    frameworks: Sequence[RegulatoryFramework],
    categories: Sequence[ReportingCategory],
) -> None:
    """Validate ChangeClassification records against impacted products, frameworks, and categories."""
    chg_by_id = {c.strid: c for c in changes}
    ma_by_id = {m.strid: m for m in authorisations}
    fw_by_id = {f.strid: f for f in frameworks}
    cat_by_id = {c.strid: c for c in categories}

    for cc in classifications:
        chg = chg_by_id.get(cc.change_strid)
        ma = ma_by_id.get(cc.authorisation_strid)
        if chg is None or ma is None:
            raise ValueError("ChangeClassification references unknown change or authorisation.")
        if ma.product_strid not in chg.product_strids:
            raise ValueError(f"Authorisation {ma.licence_number} product is not in change {chg.strid}.")
        fw = fw_by_id[ma.framework_strid]
        if cc.status == ClassificationStatus.CONFIRMED:
            if fw.status != FrameworkStatus.VERIFIED:
                raise ValueError(f"Cannot confirm classification under UNVERIFIED framework {fw.code}.")
            cat = cat_by_id.get(cc.reporting_category_strid)
            if cat is None or cat.framework_strid != ma.framework_strid:
                raise ValueError(f"Category does not belong to authorisation framework {fw.code}.")


def authorisations_covering_territory(
    product_strid: Strid,
    target_territory_strid: Strid,
    authorisations: Sequence[MarketingAuthorisation],
    authorities: Sequence[RegulatoryAuthority],
    territories: Sequence[Territory],
) -> tuple[MarketingAuthorisation, ...]:
    """Return active MarketingAuthorisations covering a target territory directly or via supranational coverage."""
    a_by_id = {a.strid: a for a in authorities}
    t_by_id = {t.strid: t for t in territories}
    matches = []
    for ma in authorisations:
        if ma.product_strid != product_strid:
            continue
        ma_territory = t_by_id[a_by_id[ma.authority_strid].territory_strid]
        if ma_territory.strid == target_territory_strid or target_territory_strid in ma_territory.covered_territory_strids:
            matches.append(ma)
    return tuple(matches)


def rollup_change_impact(
    change_strid: Strid,
    classifications: Sequence[ChangeClassification],
    authorisations: Sequence[MarketingAuthorisation],
    frameworks: Sequence[RegulatoryFramework],
    categories: Sequence[ReportingCategory],
) -> Counter[RegulatoryModel | str]:
    """Summarize confirmed actions by RegulatoryModel and surface unresolved/unverified blockers."""
    ma_by_id = {m.strid: m for m in authorisations}
    fw_by_id = {f.strid: f for f in frameworks}
    cat_by_id = {c.strid: c for c in categories}
    summary: Counter[RegulatoryModel | str] = Counter()
    for cc in classifications:
        if cc.change_strid != change_strid:
            continue
        if cc.status == ClassificationStatus.CONFIRMED and cc.reporting_category_strid is not None:
            summary[cat_by_id[cc.reporting_category_strid].regulatory_model] += 1
        elif cc.status == ClassificationStatus.PENDING and fw_by_id[ma_by_id[cc.authorisation_strid].framework_strid].status == FrameworkStatus.UNVERIFIED:
            summary["PENDING_UNVERIFIED_FRAMEWORK"] += 1
        else:
            summary[cc.status] += 1
    return summary
