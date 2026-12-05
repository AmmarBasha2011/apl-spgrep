"""مولّد تلقائياً — مكتبة spgrep لـ APL.

مكتبة spgrep للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spgrep، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPGREP_FUNCS = {
    "سبجريب_ريب_بير_جلب_فيسيكالي_يريب": "spgrep.rep.pir.get_physically_irrep",
    "سبجريب_ريب_جمّع_جلب_وردير": "spgrep.rep.group.get_order",
    "سبجريب_ريب_جمّع_جلب_يدينتيتي_فهرس": "spgrep.rep.group.get_identity_index",
    "سبجريب_ريب_جمّع_جلب_ينفيرس_فهرس": "spgrep.rep.group.get_inverse_index",
    "سبجريب_ريب_ريبريسينتاتيون_جلب_تشاراكتير": "spgrep.rep.representation.get_character",
    "سبجريب_ريب_ريبريسينتاتيون_جلب_ديريكت_ضرب": "spgrep.rep.representation.get_direct_product",
    "سبجريب_ريب_ريبريسينتاتيون_جلب_ينتيرتوينير": "spgrep.rep.representation.get_intertwiner",
    "سبجريب_ريب_ريبريسينتاتيون_هل_ريبريسينتاتيون": "spgrep.rep.representation.is_representation",
    "سبجريب_ريب_ريبريسينتاتيون_هل_ونيتاري": "spgrep.rep.representation.is_unitary",
    "سبجريب_ريب_يريبس_بروجيكت_إلى_يريب": "spgrep.rep.irreps.project_to_irrep",
    "سبجريب_ريب_يريبس_فروبينيوس_ستشور_ينديكاتور": "spgrep.rep.irreps.frobenius_schur_indicator",
    "سبجريب_ريب_يريبس_هل_فريد_يريبس": "spgrep.rep.irreps.is_unique_irreps",
    "سبجريب_ريب_يريبس_هل_يكويفالينت_يريب": "spgrep.rep.irreps.is_equivalent_irrep",
    "سبجريب_ريب_ينوميرات_ديكومبوس_ريبريسينتاتيون": "spgrep.rep.enumerate.decompose_representation",
    "سبجريب_ريب_ينوميرات_ينوميرات_ونيتاري_يريبس_فروم_ريجولار_ريبريسينتاتيون": "spgrep.rep.enumerate.enumerate_unitary_irreps_from_regular_representation",
    "سبجريب_سبينور_جلب_روتاتيون_انجل_اند_اكسيس": "spgrep.spinor.get_rotation_angle_and_axis",
    "سبجريب_سبينور_جلب_سبينور_عامل_سيستيم": "spgrep.spinor.get_spinor_factor_system",
    "سبجريب_سبينور_جلب_سبينور_ونيتاري_روتاتيون": "spgrep.spinor.get_spinor_unitary_rotation",
    "سبجريب_سبينور_ينوميرات_سبينور_سمال_ريبريسينتاتيونس": "spgrep.spinor.enumerate_spinor_small_representations",
    "سبجريب_سيميتري_بوينتجراوب_تابولاتيد_بوينت_جمّع": "spgrep.symmetry.pointgroup.TabulatedPointGroup",
    "سبجريب_سيميتري_بوينتجراوب_جلب_بوينتجراوب_سلسلة_جينيراتورس": "spgrep.symmetry.pointgroup.get_pointgroup_chain_generators",
    "سبجريب_سيميتري_بوينتجراوب_جلب_جينيراتورس": "spgrep.symmetry.pointgroup.get_generators",
    "سبجريب_سيميتري_بير_بوريفي_ريل_يريب_قيمة": "spgrep.symmetry.pir.purify_real_irrep_value",
    "سبجريب_سيميتري_ترانسفورم_ترانسفورم_سيميتري_اند_كبوينت": "spgrep.symmetry.transform.transform_symmetry_and_kpoint",
    "سبجريب_سيميتري_ترانسفورم_جلب_بريميتيف_ترانسفورماتيون_ماتريكس": "spgrep.symmetry.transform.get_primitive_transformation_matrix",
    "سبجريب_سيميتري_ترانسفورم_جلب_سينتيرينج": "spgrep.symmetry.transform.get_centering",
    "سبجريب_سيميتري_ترانسفورم_جلب_كريستال_سيستيم": "spgrep.symmetry.transform.get_crystal_system",
    "سبجريب_سيميتري_ترانسفورم_فريد_بريميتيف_سيميتري": "spgrep.symmetry.transform.unique_primitive_symmetry",
    "سبجريب_سيميتري_تينسور_ابلي_ينترينسيك_سيميتري": "spgrep.symmetry.tensor.apply_intrinsic_symmetry",
    "سبجريب_سيميتري_تينسور_جلب_سيميتري_ادابتيد_تينسورس": "spgrep.symmetry.tensor.get_symmetry_adapted_tensors",
    "سبجريب_سيميتري_جمّع_تشيك_كوسيكل_شرط": "spgrep.symmetry.group.check_cocycle_condition",
    "سبجريب_سيميتري_جمّع_جلب_عامل_سيستيم_فروم_ليتل_جمّع": "spgrep.symmetry.group.get_factor_system_from_little_group",
    "سبجريب_سيميتري_جمّع_جلب_كيلي_تابل": "spgrep.symmetry.group.get_cayley_table",
    "سبجريب_سيميتري_جمّع_جلب_ليتل_جمّع": "spgrep.symmetry.group.get_little_group",
    "سبجريب_سيميتري_جمّع_جلب_ليتل_جمّع_من_بم_ك": "spgrep.symmetry.group.get_little_group_of_pm_k",
    "سبجريب_سيميتري_جمّع_ديكومبوس_حسب_ماكسيمال_سباك_سوبجراوب": "spgrep.symmetry.group.decompose_by_maximal_space_subgroup",
    "سبجريب_سيميتري_جمّع_هل_ماتريكس_جمّع": "spgrep.symmetry.group.is_matrix_group",
    "سبجريب_سيميتري_ريبريسينتاتيون_تشيك_سباسيجراوب_ريبريسينتاتيون": "spgrep.symmetry.representation.check_spacegroup_representation",
    "سبجريب_سيميتري_ريبريسينتاتيون_جلب_بروجيكتيف_ريجولار_ريبريسينتاتيون": "spgrep.symmetry.representation.get_projective_regular_representation",
    "سبجريب_سيميتري_ريبريسينتاتيون_جلب_ريجولار_ريبريسينتاتيون": "spgrep.symmetry.representation.get_regular_representation",
    "سبجريب_سيميتري_سوبجراوب_ينوميرات_بوينت_سوبجراوب": "spgrep.symmetry.subgroup.enumerate_point_subgroup",
    "سبجريب_سيميتري_سوبجراوب_ينوميرات_بوينت_سوبجراوب_نيف": "spgrep.symmetry.subgroup.enumerate_point_subgroup_naive",
    "سبجريب_سيميتري_ينوميرات_بوريفي_يريب_قيمة": "spgrep.symmetry.enumerate.purify_irrep_value",
    "سبجريب_سيميتري_ينوميرات_ينوميرات_سمال_ريبريسينتاتيونس": "spgrep.symmetry.enumerate.enumerate_small_representations",
    "سبجريب_سيميتري_ينوميرات_ينوميرات_ونيتاري_يريبس": "spgrep.symmetry.enumerate.enumerate_unitary_irreps",
    "سبجريب_سيميتري_ينوميرات_ينوميرات_ونيتاري_يريبس_فروم_سولفابل_جمّع_سلسلة": "spgrep.symmetry.enumerate.enumerate_unitary_irreps_from_solvable_group_chain",
    "سبجريب_كور_جلب_سباسيجراوب_سبينور_يريبس": "spgrep.core.get_spacegroup_spinor_irreps",
    "سبجريب_كور_جلب_سباسيجراوب_سبينور_يريبس_فروم_بريميتيف_سيميتري": "spgrep.core.get_spacegroup_spinor_irreps_from_primitive_symmetry",
    "سبجريب_كور_جلب_سباسيجراوب_يريبس": "spgrep.core.get_spacegroup_irreps",
    "سبجريب_كور_جلب_سباسيجراوب_يريبس_فروم_بريميتيف_سيميتري": "spgrep.core.get_spacegroup_irreps_from_primitive_symmetry",
    "سبجريب_كور_جلب_كريستالوجرافيك_بوينتجراوب_سبينور_يريبس_فروم_سيميتري": "spgrep.core.get_crystallographic_pointgroup_spinor_irreps_from_symmetry",
    "سبجريب_كور_جلب_كريستالوجرافيك_بوينتجراوب_يريبس_فروم_سيميتري": "spgrep.core.get_crystallographic_pointgroup_irreps_from_symmetry",
    "سبجريب_كور_جلب_ماجنيتيك_سباسيجراوب_كوريبس_فروم_بريميتيف_سيميتري": "spgrep.core.get_magnetic_spacegroup_coreps_from_primitive_symmetry",
    "سبجريب_كوريب_جلب_كوريب_سبينور_عامل_سيستيم": "spgrep.corep.get_corep_spinor_factor_system",
    "سبجريب_كوريب_ينوميرات_سبينور_سمال_كوريبريسينتاتيونس": "spgrep.corep.enumerate_spinor_small_corepresentations",
    "سبجريب_كوريب_ينوميرات_سمال_كوريبريسينتاتيونس": "spgrep.corep.enumerate_small_corepresentations",
    "سبجريب_وتيلس_جراسمان_ديستانك": "spgrep.utils.grassmann_distance",
    "سبجريب_وتيلس_جلب_سيميتري_فروم_هال_رقم": "spgrep.utils.get_symmetry_from_hall_number",
    "سبجريب_وتيلس_نداري_2_د_إلى_ينتيجير_صف": "spgrep.utils.ndarray2d_to_integer_tuple",
    "سبجريب_وتيلس_نروت": "spgrep.utils.nroot",
    "سبجريب_وتيلس_نمط_دوت": "spgrep.utils.mode_dot",
    "سبجريب_وتيلس_هل_بريم": "spgrep.utils.is_prime",
    "سبجريب_وتيلس_هل_ينتيجير_اري": "spgrep.utils.is_integer_array",
}

SPGREP_CONSTS = {
    "سبجريب_ريب_بير_ATOL": "spgrep.rep.pir.ATOL",
    "سبجريب_ريب_بير_MAX_NUM_عشوائي_جينيراتيونس": "spgrep.rep.pir.MAX_NUM_RANDOM_GENERATIONS",
    "سبجريب_ريب_ريبريسينتاتيون_ATOL": "spgrep.rep.representation.ATOL",
    "سبجريب_ريب_ريبريسينتاتيون_MAX_NUM_عشوائي_جينيراتيونس": "spgrep.rep.representation.MAX_NUM_RANDOM_GENERATIONS",
    "سبجريب_ريب_ريبريسينتاتيون_RTOL": "spgrep.rep.representation.RTOL",
    "سبجريب_ريب_ينوميرات_MAX_NUM_عشوائي_جينيراتيونس": "spgrep.rep.enumerate.MAX_NUM_RANDOM_GENERATIONS",
    "سبجريب_ريب_ينوميرات_RTOL": "spgrep.rep.enumerate.RTOL",
    "سبجريب_سبينور_ATOL": "spgrep.spinor.ATOL",
    "سبجريب_سبينور_MAX_NUM_عشوائي_جينيراتيونس": "spgrep.spinor.MAX_NUM_RANDOM_GENERATIONS",
    "سبجريب_سبينور_RTOL": "spgrep.spinor.RTOL",
    "سبجريب_سيميتري_بير_ATOL": "spgrep.symmetry.pir.ATOL",
    "سبجريب_سيميتري_بير_MAX_NUM_عشوائي_جينيراتيونس": "spgrep.symmetry.pir.MAX_NUM_RANDOM_GENERATIONS",
    "سبجريب_سيميتري_تينسور_ATOL": "spgrep.symmetry.tensor.ATOL",
    "سبجريب_سيميتري_جمّع_ATOL": "spgrep.symmetry.group.ATOL",
    "سبجريب_سيميتري_ريبريسينتاتيون_RTOL": "spgrep.symmetry.representation.RTOL",
    "سبجريب_سيميتري_ينوميرات_ATOL": "spgrep.symmetry.enumerate.ATOL",
    "سبجريب_سيميتري_ينوميرات_MAX_NUM_عشوائي_جينيراتيونس": "spgrep.symmetry.enumerate.MAX_NUM_RANDOM_GENERATIONS",
    "سبجريب_سيميتري_ينوميرات_RTOL": "spgrep.symmetry.enumerate.RTOL",
    "سبجريب_كور_ATOL": "spgrep.core.ATOL",
    "سبجريب_كور_MAX_NUM_عشوائي_جينيراتيونس": "spgrep.core.MAX_NUM_RANDOM_GENERATIONS",
    "سبجريب_كور_RTOL": "spgrep.core.RTOL",
    "سبجريب_كوريب_ATOL": "spgrep.corep.ATOL",
    "سبجريب_كوريب_MAX_NUM_عشوائي_جينيراتيونس": "spgrep.corep.MAX_NUM_RANDOM_GENERATIONS",
    "سبجريب_كوريب_RTOL": "spgrep.corep.RTOL",
}

IMPORT_MODULES = ['spgrep', 'spgrep.core', 'spgrep.corep', 'spgrep.rep.enumerate', 'spgrep.rep.group', 'spgrep.rep.irreps', 'spgrep.rep.pir', 'spgrep.rep.representation', 'spgrep.spinor', 'spgrep.symmetry.enumerate', 'spgrep.symmetry.group', 'spgrep.symmetry.pir', 'spgrep.symmetry.pointgroup', 'spgrep.symmetry.representation', 'spgrep.symmetry.subgroup', 'spgrep.symmetry.tensor', 'spgrep.symmetry.transform', 'spgrep.utils']
IMPORT_CHECK = r"(?<![\w.])(?:spgrep)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPGREP_HELP = [
    "# spgrep - مكتبة spgrep للغة APL",
]

_SPGREP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spgrep_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPGREP_CONSTS:
        return SPGREP_CONSTS[word]
    if word in SPGREP_FUNCS:
        return SPGREP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPGREP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPGREP_TOKEN.sub(_spgrep_replace, text)
