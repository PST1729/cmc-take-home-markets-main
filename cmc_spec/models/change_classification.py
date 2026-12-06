"""A classification recorded for a marketing authorisation on a CMC change's impact assessment."""

from __future__ import annotations

from enum import StrEnum
from typing import Annotated

from pydantic import model_validator

from cmc_spec.core import DataModel, Reference, Strid
from cmc_spec.models.change import ChangeRef
from cmc_spec.models.marketing_authorisation import MarketingAuthorisationRef
from cmc_spec.models.reporting_category import ReportingCategoryRef


class ClassificationStatus(StrEnum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    AWAITING_ADVICE = "AWAITING_ADVICE"
    UNVERIFIED_FRAMEWORK = "UNVERIFIED_FRAMEWORK"
    NOT_APPLICABLE = "NOT_APPLICABLE"


class ChangeClassification(DataModel):
    """Assessment outcome for one impacted marketing authorisation on a change."""

    change_strid: ChangeRef
    authorisation_strid: MarketingAuthorisationRef
    status: ClassificationStatus
    reporting_category_strid: ReportingCategoryRef | None = None
    rationale: str = ""

    @model_validator(mode="after")
    def _validate_category_for_status(self) -> ChangeClassification:
        if self.status == ClassificationStatus.CONFIRMED and self.reporting_category_strid is None:
            raise ValueError("CONFIRMED classification requires a reporting_category_strid.")
        if self.status != ClassificationStatus.CONFIRMED and self.reporting_category_strid is not None:
            raise ValueError("reporting_category_strid must be None unless status is CONFIRMED.")
        return self


ChangeClassificationRef = Annotated[Strid, Reference(ChangeClassification)]
