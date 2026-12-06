"""A regulatory authority that oversees marketing authorisations and receives change filings."""

from __future__ import annotations

from typing import Annotated

from cmc_spec.core import DataModel, Reference, ReferenceCode, Strid, reference_data
from cmc_spec.models.territory import TerritoryRef


class RegulatoryAuthorityCode(ReferenceCode):
    US_FDA = "US_FDA"
    EU_EC_EMA = "EU_EC_EMA"
    DE_BFARM = "DE_BFARM"
    FR_ANSM = "FR_ANSM"
    NO_DMP = "NO_DMP"
    UK_MHRA = "UK_MHRA"
    CH_SWISSMEDIC = "CH_SWISSMEDIC"
    SA_SFDA = "SA_SFDA"
    ZA_SAHPRA = "ZA_SAHPRA"
    CN_NMPA = "CN_NMPA"
    BR_ANVISA = "BR_ANVISA"
    MX_COFEPRIS = "MX_COFEPRIS"
    AR_ANMAT = "AR_ANMAT"
    BN_BDMCA = "BN_BDMCA"
    KH_DDF = "KH_DDF"
    ID_BPOM = "ID_BPOM"
    LA_FDD = "LA_FDD"
    MY_NPRA = "MY_NPRA"
    MM_FDA = "MM_FDA"
    PH_FDA = "PH_FDA"
    SG_HSA = "SG_HSA"
    TH_FDA = "TH_FDA"
    TL_DNFM = "TL_DNFM"
    VN_DAV = "VN_DAV"


@reference_data
class RegulatoryAuthority(DataModel):
    """A national or supranational medicines regulator tied to its territory."""

    code: RegulatoryAuthorityCode
    name: str
    territory_strid: TerritoryRef


RegulatoryAuthorityRef = Annotated[Strid, Reference(RegulatoryAuthority)]
