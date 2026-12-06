"""Seeded regulatory authorities for all in-scope territories."""

from __future__ import annotations

from cmc_spec.core import seed_strid
from cmc_spec.data.territories import TERRITORIES_BY_CODE
from cmc_spec.models.regulatory_authority import RegulatoryAuthority, RegulatoryAuthorityCode
from cmc_spec.models.territory import TerritoryCode

REGULATORY_AUTHORITIES: tuple[RegulatoryAuthority, ...] = (
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.US_FDA),
        code=RegulatoryAuthorityCode.US_FDA,
        name="U.S. Food and Drug Administration (CDER / CBER)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.US].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.EU_EC_EMA),
        code=RegulatoryAuthorityCode.EU_EC_EMA,
        name="European Commission / European Medicines Agency (EMA)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.EU_EEA].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.DE_BFARM),
        code=RegulatoryAuthorityCode.DE_BFARM,
        name="Federal Institute for Drugs and Medical Devices (BfArM)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.DE].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.FR_ANSM),
        code=RegulatoryAuthorityCode.FR_ANSM,
        name="National Agency for the Safety of Medicines and Health Products (ANSM)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.FR].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.NO_DMP),
        code=RegulatoryAuthorityCode.NO_DMP,
        name="Norwegian Medical Products Agency (DMP)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.NO].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.UK_MHRA),
        code=RegulatoryAuthorityCode.UK_MHRA,
        name="Medicines and Healthcare products Regulatory Agency (MHRA)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.GB].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.CH_SWISSMEDIC),
        code=RegulatoryAuthorityCode.CH_SWISSMEDIC,
        name="Swissmedic (Swiss Agency for Therapeutic Products)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.CH].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.SA_SFDA),
        code=RegulatoryAuthorityCode.SA_SFDA,
        name="Saudi Food and Drug Authority (SFDA)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.SA].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.ZA_SAHPRA),
        code=RegulatoryAuthorityCode.ZA_SAHPRA,
        name="South African Health Products Regulatory Authority (SAHPRA)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.ZA].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.CN_NMPA),
        code=RegulatoryAuthorityCode.CN_NMPA,
        name="National Medical Products Administration (NMPA)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.CN].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.BR_ANVISA),
        code=RegulatoryAuthorityCode.BR_ANVISA,
        name="Agência Nacional de Vigilância Sanitária (ANVISA)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.BR].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.MX_COFEPRIS),
        code=RegulatoryAuthorityCode.MX_COFEPRIS,
        name="Comisión Federal para la Protección contra Riesgos Sanitarios (COFEPRIS)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.MX].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.AR_ANMAT),
        code=RegulatoryAuthorityCode.AR_ANMAT,
        name="Administración Nacional de Medicamentos, Alimentos y Tecnología Médica (ANMAT)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.AR].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.BN_BDMCA),
        code=RegulatoryAuthorityCode.BN_BDMCA,
        name="Brunei Darussalam Medicines Control Authority (BDMCA)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.BN].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.KH_DDF),
        code=RegulatoryAuthorityCode.KH_DDF,
        name="Department of Drugs and Food (DDF), Ministry of Health",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.KH].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.ID_BPOM),
        code=RegulatoryAuthorityCode.ID_BPOM,
        name="Badan Pengawas Obat dan Makanan (BPOM)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.ID].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.LA_FDD),
        code=RegulatoryAuthorityCode.LA_FDD,
        name="Food and Drug Department (FDD), Ministry of Health",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.LA].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.MY_NPRA),
        code=RegulatoryAuthorityCode.MY_NPRA,
        name="National Pharmaceutical Regulatory Agency (NPRA)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.MY].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.MM_FDA),
        code=RegulatoryAuthorityCode.MM_FDA,
        name="Department of Food and Drug Administration, Ministry of Health",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.MM].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.PH_FDA),
        code=RegulatoryAuthorityCode.PH_FDA,
        name="Food and Drug Administration (FDA Philippines)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.PH].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.SG_HSA),
        code=RegulatoryAuthorityCode.SG_HSA,
        name="Health Sciences Authority (HSA)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.SG].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.TH_FDA),
        code=RegulatoryAuthorityCode.TH_FDA,
        name="Thai Food and Drug Administration (Thai FDA)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.TH].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.TL_DNFM),
        code=RegulatoryAuthorityCode.TL_DNFM,
        name="National Directorate of Pharmacy and Medicines (DNFM), Ministry of Health",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.TL].strid,
    ),
    RegulatoryAuthority(
        strid=seed_strid("regulatory_authority", RegulatoryAuthorityCode.VN_DAV),
        code=RegulatoryAuthorityCode.VN_DAV,
        name="Drug Administration of Vietnam (DAV)",
        territory_strid=TERRITORIES_BY_CODE[TerritoryCode.VN].strid,
    ),
)

REGULATORY_AUTHORITIES_BY_CODE = {row.code: row for row in REGULATORY_AUTHORITIES}
