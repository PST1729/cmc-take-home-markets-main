"""A governing post-approval change framework defining a jurisdiction's reporting categories."""

from __future__ import annotations

from enum import StrEnum
from typing import Annotated

from pydantic import Field

from cmc_spec.core import DataModel, ImmutableSet, Reference, ReferenceCode, Strid, reference_data
from cmc_spec.models.territory import TerritoryRef


class FrameworkStatus(StrEnum):
    VERIFIED = "VERIFIED"
    UNVERIFIED = "UNVERIFIED"


class RegulatoryFrameworkCode(ReferenceCode):
    US_FDA = "US_FDA"
    EU_VARIATIONS = "EU_VARIATIONS"
    UK_MHRA = "UK_MHRA"
    CH_SWISSMEDIC = "CH_SWISSMEDIC"
    SA_SFDA = "SA_SFDA"
    ZA_SAHPRA = "ZA_SAHPRA"
    CN_NMPA = "CN_NMPA"
    BR_SYNTHETIC = "BR_SYNTHETIC"
    BR_BIOLOGICAL = "BR_BIOLOGICAL"
    MX_COFEPRIS = "MX_COFEPRIS"
    AR_SYNTHETIC = "AR_SYNTHETIC"
    AR_BIOLOGICAL = "AR_BIOLOGICAL"
    SG_HSA = "SG_HSA"
    MY_NPRA_MVG = "MY_NPRA_MVG"
    PH_FDA = "PH_FDA"
    ID_BPOM = "ID_BPOM"
    VN_DAV = "VN_DAV"
    TH_FDA = "TH_FDA"
    BN_BDMCA = "BN_BDMCA"
    KH_UNVERIFIED = "KH_UNVERIFIED"
    LA_UNVERIFIED = "LA_UNVERIFIED"
    MM_UNVERIFIED = "MM_UNVERIFIED"
    TL_UNVERIFIED = "TL_UNVERIFIED"


@reference_data
class RegulatoryFramework(DataModel):
    """A legal rule set governing post-approval CMC change classification."""

    code: RegulatoryFrameworkCode
    name: str
    territory_strids: ImmutableSet[TerritoryRef] = Field(min_length=1)
    status: FrameworkStatus = FrameworkStatus.VERIFIED


RegulatoryFrameworkRef = Annotated[Strid, Reference(RegulatoryFramework)]
