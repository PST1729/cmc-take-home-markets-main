"""An active marketing authorisation (licence) held for a product in a territory."""

from __future__ import annotations

from enum import StrEnum
from typing import Annotated

from pydantic import Field

from cmc_spec.core import DataModel, Reference, Strid
from cmc_spec.models.product import ProductRef
from cmc_spec.models.regulatory_authority import RegulatoryAuthorityRef
from cmc_spec.models.regulatory_framework import RegulatoryFrameworkRef
from cmc_spec.models.territory import TerritoryRef


class AuthorisationRoute(StrEnum):
    """Procedural route by which a marketing authorisation was granted."""

    CENTRALISED = "CENTRALISED"
    MRP = "MRP"
    DCP = "DCP"
    NATIONAL = "NATIONAL"


class MarketingAuthorisation(DataModel):
    """A customer's active product licence in a territory under an authority and framework."""

    product_strid: ProductRef
    territory_strid: TerritoryRef
    authority_strid: RegulatoryAuthorityRef
    framework_strid: RegulatoryFrameworkRef
    route: AuthorisationRoute
    licence_number: str = Field(min_length=1)


MarketingAuthorisationRef = Annotated[Strid, Reference(MarketingAuthorisation)]
