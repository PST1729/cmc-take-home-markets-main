"""A reporting category within a regulatory framework, mapped to a normalized regulatory model."""

from __future__ import annotations

from enum import StrEnum
from typing import Annotated

from cmc_spec.core import DataModel, Reference, ReferenceCode, Strid, reference_data
from cmc_spec.models.regulatory_framework import RegulatoryFrameworkRef


class RegulatoryModel(StrEnum):
    """Cross-jurisdiction action behavior implied by a reporting category."""

    PRIOR_APPROVAL = "PRIOR_APPROVAL"
    NOTIFY_THEN_WAIT = "NOTIFY_THEN_WAIT"
    NOTIFY_AT_IMPLEMENTATION = "NOTIFY_AT_IMPLEMENTATION"
    DO_AND_DOCUMENT = "DO_AND_DOCUMENT"
    PQS_NO_FILING = "PQS_NO_FILING"
    REGISTRATION = "REGISTRATION"


class ReportingCategoryCode(ReferenceCode):
    US_PAS = "US_PAS"
    US_CBE_30 = "US_CBE_30"
    US_CBE_0 = "US_CBE_0"
    US_AR = "US_AR"
    US_PQS_NOFILE = "US_PQS_NOFILE"

    EU_IA = "EU_IA"
    EU_IA_IN = "EU_IA_IN"
    EU_IB = "EU_IB"
    EU_II = "EU_II"
    EU_EXT = "EU_EXT"
    EU_VACC = "EU_VACC"

    UK_IA = "UK_IA"
    UK_IA_IN = "UK_IA_IN"
    UK_IB = "UK_IB"
    UK_II = "UK_II"
    UK_EXT = "UK_EXT"

    CH_IA = "CH_IA"
    CH_IA_IN = "CH_IA_IN"
    CH_IB = "CH_IB"
    CH_II = "CH_II"
    CH_EXT = "CH_EXT"

    SA_IA = "SA_IA"
    SA_IA_IN = "SA_IA_IN"
    SA_IB = "SA_IB"
    SA_II = "SA_II"
    SA_NEW_APP = "SA_NEW_APP"

    ZA_IA = "ZA_IA"
    ZA_IA_IN = "ZA_IA_IN"
    ZA_IB = "ZA_IB"
    ZA_II = "ZA_II"
    ZA_EXT = "ZA_EXT"
    ZA_CV = "ZA_CV"
    ZA_EDITORIAL = "ZA_EDITORIAL"

    CN_SUPP = "CN_SUPP"
    CN_REC = "CN_REC"
    CN_AR = "CN_AR"

    BR_SYN_HMP = "BR_SYN_HMP"
    BR_SYN_II_PROT = "BR_SYN_II_PROT"
    BR_SYN_PA = "BR_SYN_PA"
    BR_SYN_BULA_ROT = "BR_SYN_BULA_ROT"

    BR_BIO_MAIOR = "BR_BIO_MAIOR"
    BR_BIO_MOD = "BR_BIO_MOD"
    BR_BIO_MENOR = "BR_BIO_MENOR"
    BR_BIO_EFF_SAFETY = "BR_BIO_EFF_SAFETY"

    MX_MCRS_MENOR = "MX_MCRS_MENOR"
    MX_MCRS_MODERADA = "MX_MCRS_MODERADA"
    MX_MCRS_MAYOR = "MX_MCRS_MAYOR"

    AR_MOD_PREV = "AR_MOD_PREV"
    AR_MOD_NOTIF = "AR_MOD_NOTIF"

    SG_MAV_1 = "SG_MAV_1"
    SG_MAV_2 = "SG_MAV_2"
    SG_MIV_1 = "SG_MIV_1"
    SG_MIV_2_NOTIFICATION = "SG_MIV_2_NOTIFICATION"
    SG_MIV_2_DO_AND_TELL = "SG_MIV_2_DO_AND_TELL"
    SG_NO_NOTIFICATION = "SG_NO_NOTIFICATION"

    MY_MAV = "MY_MAV"
    MY_MIV_PA = "MY_MIV_PA"
    MY_MIV_PA_TELL_AND_DO = "MY_MIV_PA_TELL_AND_DO"
    MY_MIV_N = "MY_MIV_N"

    PH_MAV = "PH_MAV"
    PH_MAV_PH = "PH_MAV_PH"
    PH_MIV_PA = "PH_MIV_PA"
    PH_MIV_PH = "PH_MIV_PH"
    PH_MIV_N = "PH_MIV_N"
    PH_MIV_PH_N = "PH_MIV_PH_N"

    ID_VARIASI_MAJOR = "ID_VARIASI_MAJOR"
    ID_VARIASI_MINOR = "ID_VARIASI_MINOR"
    ID_VARIASI_NOTIFIKASI = "ID_VARIASI_NOTIFIKASI"

    VN_MAV = "VN_MAV"
    VN_MIV_PA = "VN_MIV_PA"
    VN_MIV_N = "VN_MIV_N"

    TH_MAV = "TH_MAV"
    TH_MIV_PA = "TH_MIV_PA"
    TH_MIV_N = "TH_MIV_N"

    BN_MAV = "BN_MAV"
    BN_MIV_PA = "BN_MIV_PA"
    BN_MIV_N = "BN_MIV_N"


@reference_data
class ReportingCategory(DataModel):
    """A framework-scoped reporting category a CMC change can fall into."""

    code: ReportingCategoryCode
    framework_strid: RegulatoryFrameworkRef
    local_code: str
    name: str
    regulatory_model: RegulatoryModel


ReportingCategoryRef = Annotated[Strid, Reference(ReportingCategory)]
