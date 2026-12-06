"""A country or supranational licensing territory where products can be licensed or covered."""

from __future__ import annotations

from typing import Annotated

from cmc_spec.core import DataModel, ImmutableSet, Reference, ReferenceCode, Strid, reference_data


class TerritoryCode(ReferenceCode):
    US = "US"
    EU_EEA = "EU_EEA"
    DE = "DE"
    FR = "FR"
    NO = "NO"
    GB = "GB"
    CH = "CH"
    SA = "SA"
    ZA = "ZA"
    CN = "CN"
    BR = "BR"
    MX = "MX"
    AR = "AR"
    BN = "BN"
    KH = "KH"
    ID = "ID"
    LA = "LA"
    MY = "MY"
    MM = "MM"
    PH = "PH"
    SG = "SG"
    TH = "TH"
    TL = "TL"
    VN = "VN"


@reference_data
class Territory(DataModel):
    """A licensing territory. Supranational areas list covered member territories."""

    code: TerritoryCode
    name: str
    covered_territory_strids: ImmutableSet[TerritoryRef] = frozenset()


TerritoryRef = Annotated[Strid, Reference(Territory)]
Territory.model_rebuild()
