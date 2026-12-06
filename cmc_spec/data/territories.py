"""Seeded in-scope territories (23 countries plus the supranational EU/EEA area)."""

from __future__ import annotations

from cmc_spec.core import seed_strid
from cmc_spec.models.territory import Territory, TerritoryCode

_COUNTRY_TERRITORIES: tuple[Territory, ...] = (
    Territory(strid=seed_strid("territory", TerritoryCode.US), code=TerritoryCode.US, name="United States"),
    Territory(strid=seed_strid("territory", TerritoryCode.DE), code=TerritoryCode.DE, name="Germany"),
    Territory(strid=seed_strid("territory", TerritoryCode.FR), code=TerritoryCode.FR, name="France"),
    Territory(strid=seed_strid("territory", TerritoryCode.NO), code=TerritoryCode.NO, name="Norway"),
    Territory(strid=seed_strid("territory", TerritoryCode.GB), code=TerritoryCode.GB, name="United Kingdom"),
    Territory(strid=seed_strid("territory", TerritoryCode.CH), code=TerritoryCode.CH, name="Switzerland"),
    Territory(strid=seed_strid("territory", TerritoryCode.SA), code=TerritoryCode.SA, name="Saudi Arabia"),
    Territory(strid=seed_strid("territory", TerritoryCode.ZA), code=TerritoryCode.ZA, name="South Africa"),
    Territory(strid=seed_strid("territory", TerritoryCode.CN), code=TerritoryCode.CN, name="China"),
    Territory(strid=seed_strid("territory", TerritoryCode.BR), code=TerritoryCode.BR, name="Brazil"),
    Territory(strid=seed_strid("territory", TerritoryCode.MX), code=TerritoryCode.MX, name="Mexico"),
    Territory(strid=seed_strid("territory", TerritoryCode.AR), code=TerritoryCode.AR, name="Argentina"),
    Territory(strid=seed_strid("territory", TerritoryCode.BN), code=TerritoryCode.BN, name="Brunei Darussalam"),
    Territory(strid=seed_strid("territory", TerritoryCode.KH), code=TerritoryCode.KH, name="Cambodia"),
    Territory(strid=seed_strid("territory", TerritoryCode.ID), code=TerritoryCode.ID, name="Indonesia"),
    Territory(strid=seed_strid("territory", TerritoryCode.LA), code=TerritoryCode.LA, name="Lao PDR"),
    Territory(strid=seed_strid("territory", TerritoryCode.MY), code=TerritoryCode.MY, name="Malaysia"),
    Territory(strid=seed_strid("territory", TerritoryCode.MM), code=TerritoryCode.MM, name="Myanmar"),
    Territory(strid=seed_strid("territory", TerritoryCode.PH), code=TerritoryCode.PH, name="Philippines"),
    Territory(strid=seed_strid("territory", TerritoryCode.SG), code=TerritoryCode.SG, name="Singapore"),
    Territory(strid=seed_strid("territory", TerritoryCode.TH), code=TerritoryCode.TH, name="Thailand"),
    Territory(strid=seed_strid("territory", TerritoryCode.TL), code=TerritoryCode.TL, name="Timor-Leste"),
    Territory(strid=seed_strid("territory", TerritoryCode.VN), code=TerritoryCode.VN, name="Viet Nam"),
)

_BY_CODE = {row.code: row for row in _COUNTRY_TERRITORIES}

TERRITORIES: tuple[Territory, ...] = (
    *_COUNTRY_TERRITORIES,
    Territory(
        strid=seed_strid("territory", TerritoryCode.EU_EEA),
        code=TerritoryCode.EU_EEA,
        name="European Union / European Economic Area",
        covered_territory_strids={
            _BY_CODE[TerritoryCode.DE].strid,
            _BY_CODE[TerritoryCode.FR].strid,
            _BY_CODE[TerritoryCode.NO].strid,
        },
    ),
)

TERRITORIES_BY_CODE = {row.code: row for row in TERRITORIES}
