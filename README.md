Last updated: 2026-12-05

# مكتبة spgrep للغة APL

مكتبة spgrep للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spgrep`.

## التثبيت

```
عمار مكتبة تحميل spgrep
```

أو من داخل مشروعك:

```apl
استورد spgrep
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spgrep`، فلازم تكون متسطبة:

```
pip install spgrep
```

## الكلمات اللي بتضيفها

**87 عنصراً عربياً** (الدوال: 63، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبجريب_ريب_بير_جلب_فيسيكالي_يريب` | `spgrep.rep.pir.get_physically_irrep` | دالة |
| `سبجريب_ريب_جمّع_جلب_وردير` | `spgrep.rep.group.get_order` | دالة |
| `سبجريب_ريب_جمّع_جلب_يدينتيتي_فهرس` | `spgrep.rep.group.get_identity_index` | دالة |
| `سبجريب_ريب_جمّع_جلب_ينفيرس_فهرس` | `spgrep.rep.group.get_inverse_index` | دالة |
| `سبجريب_ريب_ريبريسينتاتيون_جلب_تشاراكتير` | `spgrep.rep.representation.get_character` | دالة |
| `سبجريب_ريب_ريبريسينتاتيون_جلب_ديريكت_ضرب` | `spgrep.rep.representation.get_direct_product` | دالة |
| `سبجريب_ريب_ريبريسينتاتيون_جلب_ينتيرتوينير` | `spgrep.rep.representation.get_intertwiner` | دالة |
| `سبجريب_ريب_ريبريسينتاتيون_هل_ريبريسينتاتيون` | `spgrep.rep.representation.is_representation` | دالة |
| `سبجريب_ريب_ريبريسينتاتيون_هل_ونيتاري` | `spgrep.rep.representation.is_unitary` | دالة |
| `سبجريب_ريب_يريبس_بروجيكت_إلى_يريب` | `spgrep.rep.irreps.project_to_irrep` | دالة |
| `سبجريب_ريب_يريبس_فروبينيوس_ستشور_ينديكاتور` | `spgrep.rep.irreps.frobenius_schur_indicator` | دالة |
| `سبجريب_ريب_يريبس_هل_فريد_يريبس` | `spgrep.rep.irreps.is_unique_irreps` | دالة |
| `سبجريب_ريب_يريبس_هل_يكويفالينت_يريب` | `spgrep.rep.irreps.is_equivalent_irrep` | دالة |
| `سبجريب_ريب_ينوميرات_ديكومبوس_ريبريسينتاتيون` | `spgrep.rep.enumerate.decompose_representation` | دالة |
| `سبجريب_ريب_ينوميرات_ينوميرات_ونيتاري_يريبس_فروم_ريجولار_ريبريسينتاتيون` | `spgrep.rep.enumerate.enumerate_unitary_irreps_from_regular_representation` | دالة |
| `سبجريب_سبينور_جلب_روتاتيون_انجل_اند_اكسيس` | `spgrep.spinor.get_rotation_angle_and_axis` | دالة |
| `سبجريب_سبينور_جلب_سبينور_عامل_سيستيم` | `spgrep.spinor.get_spinor_factor_system` | دالة |
| `سبجريب_سبينور_جلب_سبينور_ونيتاري_روتاتيون` | `spgrep.spinor.get_spinor_unitary_rotation` | دالة |
| `سبجريب_سبينور_ينوميرات_سبينور_سمال_ريبريسينتاتيونس` | `spgrep.spinor.enumerate_spinor_small_representations` | دالة |
| `سبجريب_سيميتري_بوينتجراوب_تابولاتيد_بوينت_جمّع` | `spgrep.symmetry.pointgroup.TabulatedPointGroup` | دالة |
| `سبجريب_سيميتري_بوينتجراوب_جلب_بوينتجراوب_سلسلة_جينيراتورس` | `spgrep.symmetry.pointgroup.get_pointgroup_chain_generators` | دالة |
| `سبجريب_سيميتري_بوينتجراوب_جلب_جينيراتورس` | `spgrep.symmetry.pointgroup.get_generators` | دالة |
| `سبجريب_سيميتري_بير_بوريفي_ريل_يريب_قيمة` | `spgrep.symmetry.pir.purify_real_irrep_value` | دالة |
| `سبجريب_سيميتري_ترانسفورم_ترانسفورم_سيميتري_اند_كبوينت` | `spgrep.symmetry.transform.transform_symmetry_and_kpoint` | دالة |
| `سبجريب_سيميتري_ترانسفورم_جلب_بريميتيف_ترانسفورماتيون_ماتريكس` | `spgrep.symmetry.transform.get_primitive_transformation_matrix` | دالة |
| `سبجريب_سيميتري_ترانسفورم_جلب_سينتيرينج` | `spgrep.symmetry.transform.get_centering` | دالة |
| `سبجريب_سيميتري_ترانسفورم_جلب_كريستال_سيستيم` | `spgrep.symmetry.transform.get_crystal_system` | دالة |
| `سبجريب_سيميتري_ترانسفورم_فريد_بريميتيف_سيميتري` | `spgrep.symmetry.transform.unique_primitive_symmetry` | دالة |
| `سبجريب_سيميتري_تينسور_ابلي_ينترينسيك_سيميتري` | `spgrep.symmetry.tensor.apply_intrinsic_symmetry` | دالة |
| `سبجريب_سيميتري_تينسور_جلب_سيميتري_ادابتيد_تينسورس` | `spgrep.symmetry.tensor.get_symmetry_adapted_tensors` | دالة |
| `سبجريب_سيميتري_جمّع_تشيك_كوسيكل_شرط` | `spgrep.symmetry.group.check_cocycle_condition` | دالة |
| `سبجريب_سيميتري_جمّع_جلب_عامل_سيستيم_فروم_ليتل_جمّع` | `spgrep.symmetry.group.get_factor_system_from_little_group` | دالة |
| `سبجريب_سيميتري_جمّع_جلب_كيلي_تابل` | `spgrep.symmetry.group.get_cayley_table` | دالة |
| `سبجريب_سيميتري_جمّع_جلب_ليتل_جمّع` | `spgrep.symmetry.group.get_little_group` | دالة |
| `سبجريب_سيميتري_جمّع_جلب_ليتل_جمّع_من_بم_ك` | `spgrep.symmetry.group.get_little_group_of_pm_k` | دالة |
| `سبجريب_سيميتري_جمّع_ديكومبوس_حسب_ماكسيمال_سباك_سوبجراوب` | `spgrep.symmetry.group.decompose_by_maximal_space_subgroup` | دالة |
| `سبجريب_سيميتري_جمّع_هل_ماتريكس_جمّع` | `spgrep.symmetry.group.is_matrix_group` | دالة |
| `سبجريب_سيميتري_ريبريسينتاتيون_تشيك_سباسيجراوب_ريبريسينتاتيون` | `spgrep.symmetry.representation.check_spacegroup_representation` | دالة |
| `سبجريب_سيميتري_ريبريسينتاتيون_جلب_بروجيكتيف_ريجولار_ريبريسينتاتيون` | `spgrep.symmetry.representation.get_projective_regular_representation` | دالة |
| `سبجريب_سيميتري_ريبريسينتاتيون_جلب_ريجولار_ريبريسينتاتيون` | `spgrep.symmetry.representation.get_regular_representation` | دالة |
| `سبجريب_سيميتري_سوبجراوب_ينوميرات_بوينت_سوبجراوب` | `spgrep.symmetry.subgroup.enumerate_point_subgroup` | دالة |
| `سبجريب_سيميتري_سوبجراوب_ينوميرات_بوينت_سوبجراوب_نيف` | `spgrep.symmetry.subgroup.enumerate_point_subgroup_naive` | دالة |
| `سبجريب_سيميتري_ينوميرات_بوريفي_يريب_قيمة` | `spgrep.symmetry.enumerate.purify_irrep_value` | دالة |
| `سبجريب_سيميتري_ينوميرات_ينوميرات_سمال_ريبريسينتاتيونس` | `spgrep.symmetry.enumerate.enumerate_small_representations` | دالة |
| `سبجريب_سيميتري_ينوميرات_ينوميرات_ونيتاري_يريبس` | `spgrep.symmetry.enumerate.enumerate_unitary_irreps` | دالة |
| `سبجريب_سيميتري_ينوميرات_ينوميرات_ونيتاري_يريبس_فروم_سولفابل_جمّع_سلسلة` | `spgrep.symmetry.enumerate.enumerate_unitary_irreps_from_solvable_group_chain` | دالة |
| `سبجريب_كور_جلب_سباسيجراوب_سبينور_يريبس` | `spgrep.core.get_spacegroup_spinor_irreps` | دالة |
| `سبجريب_كور_جلب_سباسيجراوب_سبينور_يريبس_فروم_بريميتيف_سيميتري` | `spgrep.core.get_spacegroup_spinor_irreps_from_primitive_symmetry` | دالة |
| `سبجريب_كور_جلب_سباسيجراوب_يريبس` | `spgrep.core.get_spacegroup_irreps` | دالة |
| `سبجريب_كور_جلب_سباسيجراوب_يريبس_فروم_بريميتيف_سيميتري` | `spgrep.core.get_spacegroup_irreps_from_primitive_symmetry` | دالة |
| `سبجريب_كور_جلب_كريستالوجرافيك_بوينتجراوب_سبينور_يريبس_فروم_سيميتري` | `spgrep.core.get_crystallographic_pointgroup_spinor_irreps_from_symmetry` | دالة |
| `سبجريب_كور_جلب_كريستالوجرافيك_بوينتجراوب_يريبس_فروم_سيميتري` | `spgrep.core.get_crystallographic_pointgroup_irreps_from_symmetry` | دالة |
| `سبجريب_كور_جلب_ماجنيتيك_سباسيجراوب_كوريبس_فروم_بريميتيف_سيميتري` | `spgrep.core.get_magnetic_spacegroup_coreps_from_primitive_symmetry` | دالة |
| `سبجريب_كوريب_جلب_كوريب_سبينور_عامل_سيستيم` | `spgrep.corep.get_corep_spinor_factor_system` | دالة |
| `سبجريب_كوريب_ينوميرات_سبينور_سمال_كوريبريسينتاتيونس` | `spgrep.corep.enumerate_spinor_small_corepresentations` | دالة |
| `سبجريب_كوريب_ينوميرات_سمال_كوريبريسينتاتيونس` | `spgrep.corep.enumerate_small_corepresentations` | دالة |
| `سبجريب_وتيلس_جراسمان_ديستانك` | `spgrep.utils.grassmann_distance` | دالة |
| `سبجريب_وتيلس_جلب_سيميتري_فروم_هال_رقم` | `spgrep.utils.get_symmetry_from_hall_number` | دالة |
| `سبجريب_وتيلس_نداري_2_د_إلى_ينتيجير_صف` | `spgrep.utils.ndarray2d_to_integer_tuple` | دالة |
| `سبجريب_وتيلس_نروت` | `spgrep.utils.nroot` | دالة |
| `سبجريب_وتيلس_نمط_دوت` | `spgrep.utils.mode_dot` | دالة |
| `سبجريب_وتيلس_هل_بريم` | `spgrep.utils.is_prime` | دالة |
| `سبجريب_وتيلس_هل_ينتيجير_اري` | `spgrep.utils.is_integer_array` | دالة |
| `سبجريب_ريب_بير_ATOL` | `spgrep.rep.pir.ATOL` | ثابت |
| `سبجريب_ريب_بير_MAX_NUM_عشوائي_جينيراتيونس` | `spgrep.rep.pir.MAX_NUM_RANDOM_GENERATIONS` | ثابت |
| `سبجريب_ريب_ريبريسينتاتيون_ATOL` | `spgrep.rep.representation.ATOL` | ثابت |
| `سبجريب_ريب_ريبريسينتاتيون_MAX_NUM_عشوائي_جينيراتيونس` | `spgrep.rep.representation.MAX_NUM_RANDOM_GENERATIONS` | ثابت |
| `سبجريب_ريب_ريبريسينتاتيون_RTOL` | `spgrep.rep.representation.RTOL` | ثابت |
| `سبجريب_ريب_ينوميرات_MAX_NUM_عشوائي_جينيراتيونس` | `spgrep.rep.enumerate.MAX_NUM_RANDOM_GENERATIONS` | ثابت |
| `سبجريب_ريب_ينوميرات_RTOL` | `spgrep.rep.enumerate.RTOL` | ثابت |
| `سبجريب_سبينور_ATOL` | `spgrep.spinor.ATOL` | ثابت |
| `سبجريب_سبينور_MAX_NUM_عشوائي_جينيراتيونس` | `spgrep.spinor.MAX_NUM_RANDOM_GENERATIONS` | ثابت |
| `سبجريب_سبينور_RTOL` | `spgrep.spinor.RTOL` | ثابت |
| `سبجريب_سيميتري_بير_ATOL` | `spgrep.symmetry.pir.ATOL` | ثابت |
| `سبجريب_سيميتري_بير_MAX_NUM_عشوائي_جينيراتيونس` | `spgrep.symmetry.pir.MAX_NUM_RANDOM_GENERATIONS` | ثابت |
| `سبجريب_سيميتري_تينسور_ATOL` | `spgrep.symmetry.tensor.ATOL` | ثابت |
| `سبجريب_سيميتري_جمّع_ATOL` | `spgrep.symmetry.group.ATOL` | ثابت |
| `سبجريب_سيميتري_ريبريسينتاتيون_RTOL` | `spgrep.symmetry.representation.RTOL` | ثابت |
| `سبجريب_سيميتري_ينوميرات_ATOL` | `spgrep.symmetry.enumerate.ATOL` | ثابت |
| `سبجريب_سيميتري_ينوميرات_MAX_NUM_عشوائي_جينيراتيونس` | `spgrep.symmetry.enumerate.MAX_NUM_RANDOM_GENERATIONS` | ثابت |
| `سبجريب_سيميتري_ينوميرات_RTOL` | `spgrep.symmetry.enumerate.RTOL` | ثابت |
| `سبجريب_كور_ATOL` | `spgrep.core.ATOL` | ثابت |
| `سبجريب_كور_MAX_NUM_عشوائي_جينيراتيونس` | `spgrep.core.MAX_NUM_RANDOM_GENERATIONS` | ثابت |
| `سبجريب_كور_RTOL` | `spgrep.core.RTOL` | ثابت |
| `سبجريب_كوريب_ATOL` | `spgrep.corep.ATOL` | ثابت |
| `سبجريب_كوريب_MAX_NUM_عشوائي_جينيراتيونس` | `spgrep.corep.MAX_NUM_RANDOM_GENERATIONS` | ثابت |
| `سبجريب_كوريب_RTOL` | `spgrep.corep.RTOL` | ثابت |
