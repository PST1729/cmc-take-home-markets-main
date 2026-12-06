"""Seeded reporting categories across all verified in-scope regulatory frameworks."""

from __future__ import annotations

from cmc_spec.core import seed_strid
from cmc_spec.data.regulatory_frameworks import REGULATORY_FRAMEWORKS_BY_CODE
from cmc_spec.models.regulatory_framework import RegulatoryFrameworkCode
from cmc_spec.models.reporting_category import (
    RegulatoryModel,
    ReportingCategory,
    ReportingCategoryCode,
)


def _cat(
    code: ReportingCategoryCode,
    framework: RegulatoryFrameworkCode,
    local_code: str,
    name: str,
    regulatory_model: RegulatoryModel,
) -> ReportingCategory:
    return ReportingCategory(
        strid=seed_strid("reporting_category", code),
        code=code,
        framework_strid=REGULATORY_FRAMEWORKS_BY_CODE[framework].strid,
        local_code=local_code,
        name=name,
        regulatory_model=regulatory_model,
    )


REPORTING_CATEGORIES: tuple[ReportingCategory, ...] = (
    # US FDA
    _cat(ReportingCategoryCode.US_PAS, RegulatoryFrameworkCode.US_FDA, "PAS", "Prior Approval Supplement (major change)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.US_CBE_30, RegulatoryFrameworkCode.US_FDA, "CBE-30", "Changes Being Effected in 30 Days Supplement (moderate change)", RegulatoryModel.NOTIFY_THEN_WAIT),
    _cat(ReportingCategoryCode.US_CBE_0, RegulatoryFrameworkCode.US_FDA, "CBE-0", "Changes Being Effected (immediate) Supplement (moderate change)", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.US_AR, RegulatoryFrameworkCode.US_FDA, "AR", "Annual Report (minor change)", RegulatoryModel.DO_AND_DOCUMENT),
    _cat(ReportingCategoryCode.US_PQS_NOFILE, RegulatoryFrameworkCode.US_FDA, "PQS-NOFILE", "PQS-managed change (no filing / no reporting)", RegulatoryModel.PQS_NO_FILING),
    # EU Variations
    _cat(ReportingCategoryCode.EU_IA, RegulatoryFrameworkCode.EU_VARIATIONS, "IA", "Minor variation Type IA (annual update / Do-and-Document)", RegulatoryModel.DO_AND_DOCUMENT),
    _cat(ReportingCategoryCode.EU_IA_IN, RegulatoryFrameworkCode.EU_VARIATIONS, "IA_IN", "Minor variation Type IA requiring Immediate Notification", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.EU_IB, RegulatoryFrameworkCode.EU_VARIATIONS, "IB", "Minor variation Type IB (default; Tell, Wait, Do)", RegulatoryModel.NOTIFY_THEN_WAIT),
    _cat(ReportingCategoryCode.EU_II, RegulatoryFrameworkCode.EU_VARIATIONS, "II", "Major variation Type II (Prior Approval)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.EU_EXT, RegulatoryFrameworkCode.EU_VARIATIONS, "EXT", "Extension of a marketing authorisation (Annex I)", RegulatoryModel.REGISTRATION),
    _cat(ReportingCategoryCode.EU_VACC, RegulatoryFrameworkCode.EU_VARIATIONS, "VACC", "Annual strain update of human influenza / coronavirus vaccines", RegulatoryModel.PRIOR_APPROVAL),
    # UK MHRA
    _cat(ReportingCategoryCode.UK_IA, RegulatoryFrameworkCode.UK_MHRA, "IA", "Type IA minor variation (do-and-tell / annual notification)", RegulatoryModel.DO_AND_DOCUMENT),
    _cat(ReportingCategoryCode.UK_IA_IN, RegulatoryFrameworkCode.UK_MHRA, "IA_IN", "Type IA variation requiring Immediate Notification", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.UK_IB, RegulatoryFrameworkCode.UK_MHRA, "IB", "Type IB minor variation (notify-then-wait; default)", RegulatoryModel.NOTIFY_THEN_WAIT),
    _cat(ReportingCategoryCode.UK_II, RegulatoryFrameworkCode.UK_MHRA, "II", "Type II major variation (prior approval)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.UK_EXT, RegulatoryFrameworkCode.UK_MHRA, "EXT", "Extension of the marketing authorisation (line extension)", RegulatoryModel.REGISTRATION),
    # Switzerland Swissmedic
    _cat(ReportingCategoryCode.CH_IA, RegulatoryFrameworkCode.CH_SWISSMEDIC, "IA", "Minor variation reported subsequently - Type IA", RegulatoryModel.DO_AND_DOCUMENT),
    _cat(ReportingCategoryCode.CH_IA_IN, RegulatoryFrameworkCode.CH_SWISSMEDIC, "IA_IN", "Minor variation reported subsequently - Type IAIN (immediate notification)", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.CH_IB, RegulatoryFrameworkCode.CH_SWISSMEDIC, "IB", "Minor variation reported in advance - Type IB", RegulatoryModel.NOTIFY_THEN_WAIT),
    _cat(ReportingCategoryCode.CH_II, RegulatoryFrameworkCode.CH_SWISSMEDIC, "II", "Major variation - Type II (prior approval)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.CH_EXT, RegulatoryFrameworkCode.CH_SWISSMEDIC, "EXT", "Extension of the authorisation (new authorisation procedure)", RegulatoryModel.REGISTRATION),
    # Saudi Arabia SFDA
    _cat(ReportingCategoryCode.SA_IA, RegulatoryFrameworkCode.SA_SFDA, "IA", "Minor variation Type IA (annual notification: Do and Tell)", RegulatoryModel.DO_AND_DOCUMENT),
    _cat(ReportingCategoryCode.SA_IA_IN, RegulatoryFrameworkCode.SA_SFDA, "IA_IN", "Minor variation Type IA requiring Immediate Notification", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.SA_IB, RegulatoryFrameworkCode.SA_SFDA, "IB", "Minor variation Type IB (Tell, Wait and Do)", RegulatoryModel.NOTIFY_THEN_WAIT),
    _cat(ReportingCategoryCode.SA_II, RegulatoryFrameworkCode.SA_SFDA, "II", "Major variation Type II (prior approval)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.SA_NEW_APP, RegulatoryFrameworkCode.SA_SFDA, "NEW-APP", "Change requiring a new marketing-authorisation application", RegulatoryModel.REGISTRATION),
    # South Africa SAHPRA
    _cat(ReportingCategoryCode.ZA_IA, RegulatoryFrameworkCode.ZA_SAHPRA, "IA", "Type IA minor variation (Do and Tell)", RegulatoryModel.DO_AND_DOCUMENT),
    _cat(ReportingCategoryCode.ZA_IA_IN, RegulatoryFrameworkCode.ZA_SAHPRA, "IA_IN", "Type IA_IN minor variation (immediate notification)", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.ZA_IB, RegulatoryFrameworkCode.ZA_SAHPRA, "IB", "Type IB minor variation (default: tell, wait, then implement)", RegulatoryModel.NOTIFY_THEN_WAIT),
    _cat(ReportingCategoryCode.ZA_II, RegulatoryFrameworkCode.ZA_SAHPRA, "II", "Type II major variation / Prior Approval Amendment (PAA)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.ZA_EXT, RegulatoryFrameworkCode.ZA_SAHPRA, "EXT", "Extension (line-extension) application", RegulatoryModel.REGISTRATION),
    _cat(ReportingCategoryCode.ZA_CV, RegulatoryFrameworkCode.ZA_SAHPRA, "CV", "Certificate variation (Transfer of HCR/Applicant or Proprietary Name Change)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.ZA_EDITORIAL, RegulatoryFrameworkCode.ZA_SAHPRA, "EDITORIAL", "Editorial changes to the dossier (no separate filing)", RegulatoryModel.PQS_NO_FILING),
    # China NMPA
    _cat(ReportingCategoryCode.CN_SUPP, RegulatoryFrameworkCode.CN_NMPA, "SUPP", "Major change: Supplemental Application (补充申请)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.CN_REC, RegulatoryFrameworkCode.CN_NMPA, "REC", "Moderate change: Record-filing / Bei'an (备案)", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.CN_AR, RegulatoryFrameworkCode.CN_NMPA, "AR", "Minor change: Annual Report (年度报告)", RegulatoryModel.DO_AND_DOCUMENT),
    # Brazil Synthetic (RDC 73/2016)
    _cat(ReportingCategoryCode.BR_SYN_HMP, RegulatoryFrameworkCode.BR_SYNTHETIC, "BR-SYN-HMP", "Synthetic: Immediate implementation, HMP only (no individual petition)", RegulatoryModel.DO_AND_DOCUMENT),
    _cat(ReportingCategoryCode.BR_SYN_II_PROT, RegulatoryFrameworkCode.BR_SYNTHETIC, "BR-SYN-II-PROT", "Synthetic: Immediate implementation with individual electronic petition", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.BR_SYN_PA, RegulatoryFrameworkCode.BR_SYNTHETIC, "BR-SYN-PA", "Synthetic: Prior approval (aprovação prévia)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.BR_SYN_BULA_ROT, RegulatoryFrameworkCode.BR_SYNTHETIC, "BR-SYN-BULA-ROT", "Synthetic: Labeling/leaflet (bula/rotulagem) notification", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    # Brazil Biological (RDC 913/2024)
    _cat(ReportingCategoryCode.BR_BIO_MAIOR, RegulatoryFrameworkCode.BR_BIOLOGICAL, "BR-BIO-MAIOR", "Biological: Major quality change (alteração maior de qualidade)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.BR_BIO_MOD, RegulatoryFrameworkCode.BR_BIOLOGICAL, "BR-BIO-MOD", "Biological: Moderate quality change (alteração moderada de qualidade)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.BR_BIO_MENOR, RegulatoryFrameworkCode.BR_BIOLOGICAL, "BR-BIO-MENOR", "Biological: Minor / no-impact quality change (implementação imediata + HMP)", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.BR_BIO_EFF_SAFETY, RegulatoryFrameworkCode.BR_BIOLOGICAL, "BR-BIO-EFF-SAFETY", "Biological: Efficacy & safety changes (alterações de eficácia e segurança)", RegulatoryModel.PRIOR_APPROVAL),
    # Mexico COFEPRIS
    _cat(ReportingCategoryCode.MX_MCRS_MENOR, RegulatoryFrameworkCode.MX_COFEPRIS, "MX-MCRS-MENOR", "Minor modification to registration conditions (MCRS menor)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.MX_MCRS_MODERADA, RegulatoryFrameworkCode.MX_COFEPRIS, "MX-MCRS-MODERADA", "Moderate modification to registration conditions (MCRS moderada)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.MX_MCRS_MAYOR, RegulatoryFrameworkCode.MX_COFEPRIS, "MX-MCRS-MAYOR", "Major modification to registration conditions (MCRS mayor)", RegulatoryModel.PRIOR_APPROVAL),
    # Argentina Synthetic
    _cat(ReportingCategoryCode.AR_MOD_PREV, RegulatoryFrameworkCode.AR_SYNTHETIC, "AR-MOD-PREV", "Modification requiring prior authorization (traditional/synthetic REM)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.AR_MOD_NOTIF, RegulatoryFrameworkCode.AR_SYNTHETIC, "AR-MOD-NOTIF", "Notification-type / informative modification (traditional/synthetic REM)", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    # Singapore HSA (E4 primary source)
    _cat(ReportingCategoryCode.SG_MAV_1, RegulatoryFrameworkCode.SG_HSA, "MAV-1", "Major variation application", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.SG_MAV_2, RegulatoryFrameworkCode.SG_HSA, "MAV-2", "Major variation application: forensic reclassification", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.SG_MIV_1, RegulatoryFrameworkCode.SG_HSA, "MIV-1", "Minor variation requiring prior approval", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.SG_MIV_2_NOTIFICATION, RegulatoryFrameworkCode.SG_HSA, "MIV-2-NOTIFICATION", "Minor variation notification (40-working-day standstill)", RegulatoryModel.NOTIFY_THEN_WAIT),
    _cat(ReportingCategoryCode.SG_MIV_2_DO_AND_TELL, RegulatoryFrameworkCode.SG_HSA, "MIV-2-DO-AND-TELL", "Minor variation, do and tell (submit within 6 months)", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.SG_NO_NOTIFICATION, RegulatoryFrameworkCode.SG_HSA, "NO-NOTIFICATION", "Change not requiring notification to HSA", RegulatoryModel.PQS_NO_FILING),
    # Malaysia NPRA
    _cat(ReportingCategoryCode.MY_MAV, RegulatoryFrameworkCode.MY_NPRA_MVG, "MaV", "Major Variation", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.MY_MIV_PA, RegulatoryFrameworkCode.MY_NPRA_MVG, "MiV-PA", "Minor Variation: Prior Approval", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.MY_MIV_PA_TELL_AND_DO, RegulatoryFrameworkCode.MY_NPRA_MVG, "MiV-PA*", "Minor Variation: Prior Approval eligible for Tell & Do", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.MY_MIV_N, RegulatoryFrameworkCode.MY_NPRA_MVG, "MiV-N", "Minor Variation: Notification (Do & Tell)", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    # Philippines FDA
    _cat(ReportingCategoryCode.PH_MAV, RegulatoryFrameworkCode.PH_FDA, "MaV", "Major Variation (Tell & Do / prior approval)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.PH_MAV_PH, RegulatoryFrameworkCode.PH_FDA, "MaV-PH", "Philippine-specific Major Variation family (MaV-PH1 / MaV-PH2)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.PH_MIV_PA, RegulatoryFrameworkCode.PH_FDA, "MiV-PA", "Minor Variation: Prior Approval (Tell & Do)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.PH_MIV_PH, RegulatoryFrameworkCode.PH_FDA, "MiV-PH", "Philippine-specific Minor Variation family", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.PH_MIV_N, RegulatoryFrameworkCode.PH_FDA, "MiV-N", "Minor Variation: Notification (Do & Tell)", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    _cat(ReportingCategoryCode.PH_MIV_PH_N, RegulatoryFrameworkCode.PH_FDA, "MiV-PH-N", "Philippine-specific Minor Variation Notification", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    # Indonesia BPOM
    _cat(ReportingCategoryCode.ID_VARIASI_MAJOR, RegulatoryFrameworkCode.ID_BPOM, "Variasi Major", "Major Variation (Registrasi Variasi Major)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.ID_VARIASI_MINOR, RegulatoryFrameworkCode.ID_BPOM, "Variasi Minor", "Minor Variation (Registrasi Variasi Minor)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.ID_VARIASI_NOTIFIKASI, RegulatoryFrameworkCode.ID_BPOM, "Variasi Notifikasi", "Notification Variation (Registrasi Variasi Notifikasi)", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    # Viet Nam DAV
    _cat(ReportingCategoryCode.VN_MAV, RegulatoryFrameworkCode.VN_DAV, "MaV", "Major Variation (Circular 12/2025/TT-BYT)", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.VN_MIV_PA, RegulatoryFrameworkCode.VN_DAV, "MiV-PA", "Minor Variation requiring prior approval", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.VN_MIV_N, RegulatoryFrameworkCode.VN_DAV, "MiV-N", "Minor Variation requiring notification only", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    # Thailand FDA
    _cat(ReportingCategoryCode.TH_MAV, RegulatoryFrameworkCode.TH_FDA, "MaV", "Major Variation", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.TH_MIV_PA, RegulatoryFrameworkCode.TH_FDA, "MiV-PA", "Minor Variation: Prior Approval", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.TH_MIV_N, RegulatoryFrameworkCode.TH_FDA, "MiV-N", "Minor Variation: Notification (Do & Tell)", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
    # Brunei BDMCA
    _cat(ReportingCategoryCode.BN_MAV, RegulatoryFrameworkCode.BN_BDMCA, "MaV", "Major Variation", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.BN_MIV_PA, RegulatoryFrameworkCode.BN_BDMCA, "MiV-PA", "Minor Variation: Prior Approval", RegulatoryModel.PRIOR_APPROVAL),
    _cat(ReportingCategoryCode.BN_MIV_N, RegulatoryFrameworkCode.BN_BDMCA, "MiV-N", "Minor Variation: Notification", RegulatoryModel.NOTIFY_AT_IMPLEMENTATION),
)

REPORTING_CATEGORIES_BY_CODE = {row.code: row for row in REPORTING_CATEGORIES}
