"""Seeded regulatory frameworks governing post-approval CMC change categories."""

from __future__ import annotations

from cmc_spec.core import seed_strid
from cmc_spec.data.territories import TERRITORIES_BY_CODE
from cmc_spec.models.regulatory_framework import (
    FrameworkStatus,
    RegulatoryFramework,
    RegulatoryFrameworkCode,
)
from cmc_spec.models.territory import TerritoryCode

REGULATORY_FRAMEWORKS: tuple[RegulatoryFramework, ...] = (
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.US_FDA),
        code=RegulatoryFrameworkCode.US_FDA,
        name="US FDA Post-Approval CMC Reporting (21 CFR 314.70 / 601.12)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.US].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.EU_VARIATIONS),
        code=RegulatoryFrameworkCode.EU_VARIATIONS,
        name="EU Variations Framework (Reg (EC) 1234/2008 as amended by (EU) 2024/1701)",
        territory_strids={
            TERRITORIES_BY_CODE[TerritoryCode.EU_EEA].strid,
            TERRITORIES_BY_CODE[TerritoryCode.DE].strid,
            TERRITORIES_BY_CODE[TerritoryCode.FR].strid,
            TERRITORIES_BY_CODE[TerritoryCode.NO].strid,
        },
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.UK_MHRA),
        code=RegulatoryFrameworkCode.UK_MHRA,
        name="UK Variations Regime (Human Medicines Regulations 2012, Reg 65C & Sch 10A)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.GB].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.CH_SWISSMEDIC),
        code=RegulatoryFrameworkCode.CH_SWISSMEDIC,
        name="Swissmedic Variations & Extensions (HMG / VAM / ZL300)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.CH].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.SA_SFDA),
        code=RegulatoryFrameworkCode.SA_SFDA,
        name="SFDA Guidelines for Variation Requirements (v6.3)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.SA].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.ZA_SAHPRA),
        code=RegulatoryFrameworkCode.ZA_SAHPRA,
        name="SAHPRA Guideline for Variations (SAHPGL-HPA-06)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.ZA].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.CN_NMPA),
        code=RegulatoryFrameworkCode.CN_NMPA,
        name="China NMPA Post-Approval Change System (Order No. 27)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.CN].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.BR_SYNTHETIC),
        code=RegulatoryFrameworkCode.BR_SYNTHETIC,
        name="Brazil Synthetic & Semi-Synthetic Post-Approval Changes (ANVISA RDC 73/2016)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.BR].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.BR_BIOLOGICAL),
        code=RegulatoryFrameworkCode.BR_BIOLOGICAL,
        name="Brazil Biological Products Post-Approval Changes (ANVISA RDC 913/2024)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.BR].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.MX_COFEPRIS),
        code=RegulatoryFrameworkCode.MX_COFEPRIS,
        name="Mexico Modificaciones a las Condiciones de Registro Sanitario (RIS)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.MX].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.AR_SYNTHETIC),
        code=RegulatoryFrameworkCode.AR_SYNTHETIC,
        name="Argentina Traditional/Synthetic Post-Registration Modifications (Decreto 150/92)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.AR].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.AR_BIOLOGICAL),
        code=RegulatoryFrameworkCode.AR_BIOLOGICAL,
        name="Argentina Biological Risk-Based Modifications (Disp. ANMAT 4351/2026; tiers unenumerated)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.AR].strid},
        status=FrameworkStatus.UNVERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.SG_HSA),
        code=RegulatoryFrameworkCode.SG_HSA,
        name="Singapore HSA Therapeutic Product Variation Guidance (Appendices 13-14)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.SG].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.MY_NPRA_MVG),
        code=RegulatoryFrameworkCode.MY_NPRA_MVG,
        name="Malaysian Variation Guideline (2nd Edition, July 2022; AVG-derived)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.MY].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.PH_FDA),
        code=RegulatoryFrameworkCode.PH_FDA,
        name="Philippine Variation Guidelines v1.0 & 2025 PAC Circular (AVG + PH codes)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.PH].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.ID_BPOM),
        code=RegulatoryFrameworkCode.ID_BPOM,
        name="Indonesia BPOM Registrasi Variasi Obat (PerBPOM 24/2017 & 23/2025)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.ID].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.VN_DAV),
        code=RegulatoryFrameworkCode.VN_DAV,
        name="Viet Nam DAV Variation Scheme (Circular 12/2025/TT-BYT, Appendix II)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.VN].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.TH_FDA),
        code=RegulatoryFrameworkCode.TH_FDA,
        name="Thailand FDA Variation Framework (AVG-aligned)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.TH].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.BN_BDMCA),
        code=RegulatoryFrameworkCode.BN_BDMCA,
        name="Brunei BDMCA Variation Procedures (MaV / MiV)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.BN].strid},
        status=FrameworkStatus.VERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.KH_UNVERIFIED),
        code=RegulatoryFrameworkCode.KH_UNVERIFIED,
        name="Cambodia DDF Variation Guideline (AVG adoption unverified in E4)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.KH].strid},
        status=FrameworkStatus.UNVERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.LA_UNVERIFIED),
        code=RegulatoryFrameworkCode.LA_UNVERIFIED,
        name="Lao PDR FDD Variation Framework (unverified in E4)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.LA].strid},
        status=FrameworkStatus.UNVERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.MM_UNVERIFIED),
        code=RegulatoryFrameworkCode.MM_UNVERIFIED,
        name="Myanmar FDA Variation Framework (unverified in E4)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.MM].strid},
        status=FrameworkStatus.UNVERIFIED,
    ),
    RegulatoryFramework(
        strid=seed_strid("regulatory_framework", RegulatoryFrameworkCode.TL_UNVERIFIED),
        code=RegulatoryFrameworkCode.TL_UNVERIFIED,
        name="Timor-Leste DNFM Variation Framework (unverified in E4; omitted in E2)",
        territory_strids={TERRITORIES_BY_CODE[TerritoryCode.TL].strid},
        status=FrameworkStatus.UNVERIFIED,
    ),
)

REGULATORY_FRAMEWORKS_BY_CODE = {row.code: row for row in REGULATORY_FRAMEWORKS}
