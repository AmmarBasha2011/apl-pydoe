"""مولّد تلقائياً — مكتبة pydoe لـ APL.

مكتبة pydoe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydoe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDOE_FUNCS = {
    "بيدوي_تاجوتشي_تاجوتشي_تاجوتشي_ديسيجن": "pydoe.taguchi.taguchi.taguchi_design",
    "بيدوي_تاجوتشي_تاجوتشي_تاجوتشي_وبجيكتيف": "pydoe.taguchi.taguchi.TaguchiObjective",
    "بيدوي_تاجوتشي_تاجوتشي_جلب_ورثوجونال_اري": "pydoe.taguchi.taguchi.get_orthogonal_array",
    "بيدوي_تاجوتشي_تاجوتشي_قائمة_ورثوجونال_اريس": "pydoe.taguchi.taguchi.list_orthogonal_arrays",
    "بيدوي_تاجوتشي_تاجوتشي_كومبوت_سنر": "pydoe.taguchi.taguchi.compute_snr",
    "بيدوي_ديبوج_ديبوج_معلومات": "pydoe.debug.debug_info",
    "بيدوي_ديبوج_فورمات_ديبوج_اوتبوت": "pydoe.debug.format_debug_output",
    "بيدوي_ديبوج_مين": "pydoe.debug.main",
    "بيدوي_ريسبونس_سورفاك_بلوكينج_بلوك_كديسيجن": "pydoe.response_surface.blocking.block_ccdesign",
    "بيدوي_ريسبونس_سورفاك_بوكس_بيهنكين_بديسيجن": "pydoe.response_surface.box_behnken.bbdesign",
    "بيدوي_ريسبونس_سورفاك_دويهليرت_دويهليرت_سيمبليكس_ديسيجن": "pydoe.response_surface.doehlert.doehlert_simplex_design",
    "بيدوي_ريسبونس_سورفاك_دويهليرت_دويهليرت_شيل_ديسيجن": "pydoe.response_surface.doehlert.doehlert_shell_design",
    "بيدوي_ريسبونس_سورفاك_سمال_كومبوسيت_سمال_كومبوسيت_ديسيجن": "pydoe.response_surface.small_composite.small_composite_design",
    "بيدوي_ريسبونس_سورفاك_سينترال_كومبوسيت_كديسيجن": "pydoe.response_surface.central_composite.ccdesign",
    "بيدوي_ريسبونس_سورفاك_سينتير_ديسيجن_كرر_سينتير": "pydoe.response_surface.center_design.repeat_center",
    "بيدوي_سبارس_جريد_سبارس_جريد_دوي_سبارس_جريد": "pydoe.sparse_grid.sparse_grid.doe_sparse_grid",
    "بيدوي_سبارس_جريد_سبارس_جريد_سبارس_جريد_ديمينسيون": "pydoe.sparse_grid.sparse_grid.sparse_grid_dimension",
    "بيدوي_سباك_فيلينج_ستوتشاستيك_ديستانك_ديسيجنس_ماكسيمين_ديسيجن": "pydoe.space_filling.stochastic.distance_designs.maximin_design",
    "بيدوي_سباك_فيلينج_ستوتشاستيك_ديستانك_ديسيجنس_مينيماكس_ديسيجن": "pydoe.space_filling.stochastic.distance_designs.minimax_design",
    "بيدوي_سباك_فيلينج_ستوتشاستيك_ماكسبرو_ماكسبرو_ديسيجن": "pydoe.space_filling.stochastic.maxpro.maxpro_design",
    "بيدوي_سباك_فيلينج_ستوتشاستيك_نوله_نيرلي_ورثوجونال_لهس": "pydoe.space_filling.stochastic.nolh.nearly_orthogonal_lhs",
    "بيدوي_سباك_فيلينج_كواسي_عشوائي_رانك_1_رانك_1_لاتيك": "pydoe.space_filling.quasi_random.rank1.rank1_lattice",
    "بيدوي_سباك_فيلينج_كواسي_عشوائي_سوبول_سوبول_تسلسل": "pydoe.space_filling.quasi_random.sobol.sobol_sequence",
    "بيدوي_سباك_فيلينج_كواسي_عشوائي_سوخاريف_سوخاريف_جريد": "pydoe.space_filling.quasi_random.sukharev.sukharev_grid",
    "بيدوي_سباك_فيلينج_كواسي_عشوائي_فاور_فاور_تسلسل": "pydoe.space_filling.quasi_random.faure.faure_sequence",
    "بيدوي_سباك_فيلينج_كواسي_عشوائي_كوروبوف_كوروبوف_تسلسل": "pydoe.space_filling.quasi_random.korobov.korobov_sequence",
    "بيدوي_سباك_فيلينج_كواسي_عشوائي_نيديريتير_نيديريتير_تسلسل": "pydoe.space_filling.quasi_random.niederreiter.niederreiter_sequence",
    "بيدوي_سباك_فيلينج_كواسي_عشوائي_هالتون_التالي_بريميس": "pydoe.space_filling.quasi_random.halton.next_primes",
    "بيدوي_سباك_فيلينج_كواسي_عشوائي_هالتون_فان_دير_كوربوت": "pydoe.space_filling.quasi_random.halton.van_der_corput",
    "بيدوي_سباك_فيلينج_كواسي_عشوائي_هالتون_هالتون_تسلسل": "pydoe.space_filling.quasi_random.halton.halton_sequence",
    "بيدوي_سباك_فيلينج_كواسي_عشوائي_هالتون_هل_بريم": "pydoe.space_filling.quasi_random.halton.is_prime",
    "بيدوي_سباك_فيلينج_كواسي_عشوائي_هاميرسلي_هاميرسلي_تسلسل": "pydoe.space_filling.quasi_random.hammersley.hammersley_sequence",
    "بيدوي_سبيسياليزيد_ديفينيتيف_سكرينينج_ديفينيتيف_سكرينينج_ديسيجن": "pydoe.specialized.definitive_screening.definitive_screening_design",
    "بيدوي_سبيسياليزيد_سوبيرساتوراتيد_سوبيرساتوراتيد_ديسيجن": "pydoe.specialized.supersaturated.supersaturated_design",
    "بيدوي_سيكوينتيال_ادابتيف_سيكوينتيال_ديسيجن": "pydoe.sequential.adaptive.sequential_design",
    "بيدوي_سيكوينتيال_اكويسيتيون_بروبابيليتي_من_يمبروفيمينت": "pydoe.sequential.acquisition.probability_of_improvement",
    "بيدوي_سيكوينتيال_اكويسيتيون_وبير_كونفيدينك_باوند": "pydoe.sequential.acquisition.upper_confidence_bound",
    "بيدوي_سيكوينتيال_اكويسيتيون_يكسبيكتيد_يمبروفيمينت": "pydoe.sequential.acquisition.expected_improvement",
    "بيدوي_سيكوينتيال_جاوسيان_بروسيس_جاوسيان_بروسيس_ريجريسور": "pydoe.sequential.gaussian_process.GaussianProcessRegressor",
    "بيدوي_سيكوينتيال_جاوسيان_بروسيس_جاوسيان_بروسيس_ريجريسور_بريديكت": "pydoe.sequential.gaussian_process.GaussianProcessRegressor.predict",
    "بيدوي_سيكوينتيال_جاوسيان_بروسيس_جاوسيان_بروسيس_ريجريسور_فيت": "pydoe.sequential.gaussian_process.GaussianProcessRegressor.fit",
    "بيدوي_سينسيتيفيتي_اناليسيس_سالتيلي_سالتيلي_سامبلينج": "pydoe.sensitivity_analysis.saltelli.saltelli_sampling",
    "بيدوي_سينسيتيفيتي_اناليسيس_موريس_موريس_سامبلينج": "pydoe.sensitivity_analysis.morris.morris_sampling",
    "بيدوي_فاكتوريال_بلاكيت_بورمان_بديسيجن": "pydoe.factorial.plackett_burman.pbdesign",
    "بيدوي_فاكتوريال_بلوكينج_بلوك_فول_فاكتوريال": "pydoe.factorial.blocking.block_full_factorial",
    "بيدوي_فاكتوريال_جوهن_ثري_كوارتير_جوهن_ثري_كوارتير_ديسيجن": "pydoe.factorial.john_three_quarter.john_three_quarter_design",
    "بيدوي_فاكتوريال_فاكتوريال_الياس_فيكتور_ينديسيس": "pydoe.factorial.factorial.alias_vector_indices",
    "بيدوي_فاكتوريال_فاكتوريال_ف_2_ن": "pydoe.factorial.factorial.ff2n",
    "بيدوي_فاكتوريال_فاكتوريال_فاليدات_جينيراتور": "pydoe.factorial.factorial.validate_generator",
    "بيدوي_فاكتوريال_فاكتوريال_فراكفاكت": "pydoe.factorial.factorial.fracfact",
    "بيدوي_فاكتوريال_فاكتوريال_فراكفاكت_الياسينج": "pydoe.factorial.factorial.fracfact_aliasing",
    "بيدوي_فاكتوريال_فاكتوريال_فراكفاكت_حسب_ريس": "pydoe.factorial.factorial.fracfact_by_res",
    "بيدوي_فاكتوريال_فاكتوريال_فراكفاكت_وبت": "pydoe.factorial.factorial.fracfact_opt",
    "بيدوي_فاكتوريال_فاكتوريال_فولفاكت": "pydoe.factorial.factorial.fullfact",
    "بيدوي_كلوستيرينج_ك_مينس_سامبلينج_عشوائي_ك_مينس": "pydoe.clustering.k_means_sampling.random_k_means",
    "بيدوي_ميكستور_اكسيال_ميكستور_اكسيال_ديسيجن": "pydoe.mixture.axial.mixture_axial_design",
    "بيدوي_ميكستور_بروسيس_ميكستور_بروسيس_ديسيجن": "pydoe.mixture.process.mixture_process_design",
    "بيدوي_ميكستور_سيمبليكس_سيمبليكس_سينترويد_ديسيجن": "pydoe.mixture.simplex.simplex_centroid_design",
    "بيدوي_ميكستور_سيمبليكس_سيمبليكس_لاتيك_ديسيجن": "pydoe.mixture.simplex.simplex_lattice_design",
    "بيدوي_ميكستور_يكستريم_فيرتيسيس_يكستريم_فيرتيسيس_ديسيجن": "pydoe.mixture.extreme_vertices.extreme_vertices_design",
    "بيدوي_وبتيمال_الجوريثمس_ديتماكس": "pydoe.optimal.algorithms.detmax",
    "بيدوي_وبتيمال_الجوريثمس_سيكوينتيال_ديكسترا": "pydoe.optimal.algorithms.sequential_dykstra",
    "بيدوي_وبتيمال_الجوريثمس_سيمبل_يكستشانج_وين_ميتشيل": "pydoe.optimal.algorithms.simple_exchange_wynn_mitchell",
    "بيدوي_وبتيمال_الجوريثمس_فيدوروف": "pydoe.optimal.algorithms.fedorov",
    "بيدوي_وبتيمال_الجوريثمس_موديفيد_فيدوروف": "pydoe.optimal.algorithms.modified_fedorov",
    "بيدوي_وبتيمال_فيشير_جاكوبيان_وبتيمال_ديسيجن": "pydoe.optimal.fisher.jacobian_optimal_design",
    "بيدوي_وبتيمال_فيشير_فيشير_ينفورماتيون": "pydoe.optimal.fisher.fisher_information",
    "بيدوي_وبتيمال_كريتيريون_ا_وبتيماليتي": "pydoe.optimal.criterion.a_optimality",
    "بيدوي_وبتيمال_كريتيريون_ت_وبتيماليتي": "pydoe.optimal.criterion.t_optimality",
    "بيدوي_وبتيمال_كريتيريون_ج_وبتيماليتي": "pydoe.optimal.criterion.g_optimality",
    "بيدوي_وبتيمال_كريتيريون_د_وبتيماليتي": "pydoe.optimal.criterion.d_optimality",
    "بيدوي_وبتيمال_كريتيريون_ريجولاريزيد_ينف": "pydoe.optimal.criterion.regularized_inv",
    "بيدوي_وبتيمال_كريتيريون_س_وبتيماليتي": "pydoe.optimal.criterion.s_optimality",
    "بيدوي_وبتيمال_كريتيريون_ف_وبتيماليتي": "pydoe.optimal.criterion.v_optimality",
    "بيدوي_وبتيمال_كريتيريون_ك_وبتيماليتي": "pydoe.optimal.criterion.c_optimality",
    "بيدوي_وبتيمال_كريتيريون_ي_بريد_فاريانك": "pydoe.optimal.criterion.i_pred_variance",
    "بيدوي_وبتيمال_كريتيريون_ي_وبتيماليتي": "pydoe.optimal.criterion.e_optimality",
    "بيدوي_وبتيمال_كريتيريون_ي_وبتيماليتي_2": "pydoe.optimal.criterion.i_optimality",
    "بيدوي_وبتيمال_موديل_بويلد_ديسيجن_ماتريكس": "pydoe.optimal.model.build_design_matrix",
    "بيدوي_وبتيمال_موديل_بويلد_ونيفورم_مومينت_ماتريكس": "pydoe.optimal.model.build_uniform_moment_matrix",
    "بيدوي_وبتيمال_موديل_جينيرات_كانديدات_ضبط": "pydoe.optimal.model.generate_candidate_set",
    "بيدوي_وبتيمال_وبتيمال_وبتيمال_ديسيجن": "pydoe.optimal.optimal.optimal_design",
    "بيدوي_وبتيمال_وتيلس_كريتيريون_قيمة": "pydoe.optimal.utils.criterion_value",
    "بيدوي_وبتيمال_وتيلس_ينفورماتيون_ماتريكس": "pydoe.optimal.utils.information_matrix",
    "بيدوي_وبتيمال_يفيسينسي_ا_يفيسينسي": "pydoe.optimal.efficiency.a_efficiency",
    "بيدوي_وبتيمال_يفيسينسي_د_يفيسينسي": "pydoe.optimal.efficiency.d_efficiency",
    "بيدوي_وتيلس_وتيلس_سكال_سامبليس": "pydoe.utils.utils.scale_samples",
}

PYDOE_CONSTS = {
}

IMPORT_MODULES = ['pydoe', 'pydoe.clustering.k_means_sampling', 'pydoe.debug', 'pydoe.factorial.blocking', 'pydoe.factorial.factorial', 'pydoe.factorial.fold', 'pydoe.factorial.gsd', 'pydoe.factorial.john_three_quarter', 'pydoe.factorial.latin_square', 'pydoe.factorial.plackett_burman', 'pydoe.mixture.axial', 'pydoe.mixture.extreme_vertices', 'pydoe.mixture.process', 'pydoe.mixture.simplex', 'pydoe.optimal.algorithms', 'pydoe.optimal.criterion', 'pydoe.optimal.efficiency', 'pydoe.optimal.fisher', 'pydoe.optimal.model', 'pydoe.optimal.optimal', 'pydoe.optimal.utils', 'pydoe.response_surface.blocking', 'pydoe.response_surface.box_behnken', 'pydoe.response_surface.center_design', 'pydoe.response_surface.central_composite', 'pydoe.response_surface.doehlert', 'pydoe.response_surface.small_composite', 'pydoe.response_surface.star', 'pydoe.response_surface.union', 'pydoe.sensitivity_analysis.morris', 'pydoe.sensitivity_analysis.saltelli', 'pydoe.sequential.acquisition', 'pydoe.sequential.adaptive', 'pydoe.sequential.gaussian_process', 'pydoe.space_filling.quasi_random.cranley_patterson_shift', 'pydoe.space_filling.quasi_random.faure', 'pydoe.space_filling.quasi_random.halton', 'pydoe.space_filling.quasi_random.hammersley', 'pydoe.space_filling.quasi_random.korobov', 'pydoe.space_filling.quasi_random.niederreiter', 'pydoe.space_filling.quasi_random.rank1', 'pydoe.space_filling.quasi_random.sobol', 'pydoe.space_filling.quasi_random.sukharev', 'pydoe.space_filling.stochastic.distance_designs', 'pydoe.space_filling.stochastic.lhs', 'pydoe.space_filling.stochastic.maxpro', 'pydoe.space_filling.stochastic.nested_lhs', 'pydoe.space_filling.stochastic.nolh', 'pydoe.space_filling.stochastic.oa_lhd', 'pydoe.space_filling.stochastic.random_uniform', 'pydoe.space_filling.stochastic.sliced_lhs', 'pydoe.sparse_grid.sparse_grid', 'pydoe.specialized.definitive_screening', 'pydoe.specialized.supersaturated', 'pydoe.taguchi.taguchi', 'pydoe.utils.build_regression_matrix', 'pydoe.utils.iman_conover', 'pydoe.utils.utils', 'pydoe.utils.var_regression_matrix']
IMPORT_CHECK = r"(?<![\w.])(?:pydoe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDOE_HELP = [
    "# pydoe - مكتبة pydoe للغة APL",
]

_PYDOE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydoe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDOE_CONSTS:
        return PYDOE_CONSTS[word]
    if word in PYDOE_FUNCS:
        return PYDOE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDOE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDOE_TOKEN.sub(_pydoe_replace, text)
