"""مولّد تلقائياً — مكتبة bmcs_cross_section لـ APL.

مكتبة bmcs_cross_section للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bmcs_cross_section، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BMCS_CROSS_SECTION_FUNCS = {
    "بمكس_كروس_سيكتيون_نورمس_اسي_318_اسي318": "bmcs_cross_section.norms.aci_318.ACI318",
    "بمكس_كروس_سيكتيون_نورمس_اسي_318_اسي318_جلب_M_ن": "bmcs_cross_section.norms.aci_318.ACI318.get_M_n",
    "بمكس_كروس_سيكتيون_نورمس_اسي_318_اسي318_جلب_بيتا_1": "bmcs_cross_section.norms.aci_318.ACI318.get_beta_1",
    "بمكس_كروس_سيكتيون_نورمس_اسي_318_اسي318_جلب_و": "bmcs_cross_section.norms.aci_318.ACI318.get_w",
    "بمكس_كروس_سيكتيون_نورمس_اسي_440_اسي40": "bmcs_cross_section.norms.aci_440.ACI440",
    "بمكس_كروس_سيكتيون_نورمس_اسي_440_اسي40_جلب_M_ن": "bmcs_cross_section.norms.aci_440.ACI440.get_M_n",
    "بمكس_كروس_سيكتيون_نورمس_اسي_440_اسي40_جلب_بسي_ف": "bmcs_cross_section.norms.aci_440.ACI440.get_psi_f",
    "بمكس_كروس_سيكتيون_نورمس_اسي_440_اسي40_جلب_بسي_ك": "bmcs_cross_section.norms.aci_440.ACI440.get_psi_c",
    "بمكس_كروس_سيكتيون_نورمس_اسي_440_اسي40_جلب_بيتا_1": "bmcs_cross_section.norms.aci_440.ACI440.get_beta_1",
    "بمكس_كروس_سيكتيون_نورمس_اسي_440_اسي40_جلب_رهو_بالانسيد": "bmcs_cross_section.norms.aci_440.ACI440.get_rho_balanced",
    "بمكس_كروس_سيكتيون_نورمس_اسي_440_اسي40_جلب_و": "bmcs_cross_section.norms.aci_440.ACI440.get_w",
    "بمكس_كروس_سيكتيون_نورمس_اسي_440_اسي40_جلب_يبس_كو": "bmcs_cross_section.norms.aci_440.ACI440.get_eps_cu",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2": "bmcs_cross_section.norms.ec2.EC2",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_E_كم": "bmcs_cross_section.norms.ec2.EC2.get_E_cm",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_M_يد": "bmcs_cross_section.norms.ec2.EC2.get_M_Ed",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_ف_ك_فروم_ف_كد": "bmcs_cross_section.norms.ec2.EC2.get_f_ck_from_f_cd",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_ف_ك_فروم_ف_كم": "bmcs_cross_section.norms.ec2.EC2.get_f_ck_from_f_cm",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_ف_كتك_0_05": "bmcs_cross_section.norms.ec2.EC2.get_f_ctk_0_05",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_ف_كتك_0_95": "bmcs_cross_section.norms.ec2.EC2.get_f_ctk_0_95",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_ف_كتم": "bmcs_cross_section.norms.ec2.EC2.get_f_ctm",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_ف_كتم_فل": "bmcs_cross_section.norms.ec2.EC2.get_f_ctm_fl",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_ف_كد": "bmcs_cross_section.norms.ec2.EC2.get_f_cd",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_ف_كم": "bmcs_cross_section.norms.ec2.EC2.get_f_cm",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_مو_يدس": "bmcs_cross_section.norms.ec2.EC2.get_mu_Eds",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_مو_يدس_FRP": "bmcs_cross_section.norms.ec2.EC2.get_mu_Eds_FRP",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_ن": "bmcs_cross_section.norms.ec2.EC2.get_n",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_يبس_ك_1": "bmcs_cross_section.norms.ec2.EC2.get_eps_c1",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_يبس_ك_2": "bmcs_cross_section.norms.ec2.EC2.get_eps_c2",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_يبس_ك_3": "bmcs_cross_section.norms.ec2.EC2.get_eps_c3",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_يبس_كو_1": "bmcs_cross_section.norms.ec2.EC2.get_eps_cu1",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_يبس_كو_2": "bmcs_cross_section.norms.ec2.EC2.get_eps_cu2",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_EC2_جلب_يبس_كو_3": "bmcs_cross_section.norms.ec2.EC2.get_eps_cu3",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_كريب_شرينكاج_EC_2_كريب_شرينكاج": "bmcs_cross_section.norms.ec2_creep_shrinkage.EC2CreepShrinkage",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_كريب_شرينكاج_EC_2_كريب_شرينكاج_جلب_كريب_كويفيسينت": "bmcs_cross_section.norms.ec2_creep_shrinkage.EC2CreepShrinkage.get_creep_coefficient",
    "بمكس_كروس_سيكتيون_نورمس_يك_2_كريب_شرينكاج_EC_2_كريب_شرينكاج_جلب_يبس_كس_شرينكاج": "bmcs_cross_section.norms.ec2_creep_shrinkage.EC2CreepShrinkage.get_eps_cs_shrinkage",
}

BMCS_CROSS_SECTION_CONSTS = {
}

IMPORT_MODULES = ['bmcs_cross_section', 'bmcs_cross_section.norms.aci_318', 'bmcs_cross_section.norms.aci_440', 'bmcs_cross_section.norms.ec2', 'bmcs_cross_section.norms.ec2_creep_shrinkage']
IMPORT_CHECK = r"(?<![\w.])(?:bmcs_cross_section)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BMCS_CROSS_SECTION_HELP = [
    "# bmcs_cross_section - مكتبة bmcs_cross_section للغة APL",
]

_BMCS_CROSS_SECTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bmcs_cross_section_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BMCS_CROSS_SECTION_CONSTS:
        return BMCS_CROSS_SECTION_CONSTS[word]
    if word in BMCS_CROSS_SECTION_FUNCS:
        return BMCS_CROSS_SECTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BMCS_CROSS_SECTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BMCS_CROSS_SECTION_TOKEN.sub(_bmcs_cross_section_replace, text)
