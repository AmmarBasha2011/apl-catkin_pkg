Last updated: 2026-12-04

# مكتبة catkin_pkg للغة APL

مكتبة catkin_pkg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `catkin_pkg`.

## التثبيت

```
عمار مكتبة تحميل catkin_pkg
```

أو من داخل مشروعك:

```apl
استورد catkin_pkg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `catkin_pkg`، فلازم تكون متسطبة:

```
pip install catkin-pkg
```

## الكلمات اللي بتضيفها

**180 عنصراً عربياً** (الدوال: 164، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاتكين_بكج_باكاج_بارس_باكاج` | `catkin_pkg.package.parse_package` | دالة |
| `كاتكين_بكج_باكاج_بارس_باكاج_فور_ديستوتيلس` | `catkin_pkg.package.parse_package_for_distutils` | دالة |
| `كاتكين_بكج_باكاج_بارس_باكاج_نص` | `catkin_pkg.package.parse_package_string` | دالة |
| `كاتكين_بكج_باكاج_باكاج` | `catkin_pkg.package.Package` | دالة |
| `كاتكين_بكج_باكاج_باكاج_جلب_بويلد_نوع` | `catkin_pkg.package.Package.get_build_type` | دالة |
| `كاتكين_بكج_باكاج_باكاج_جلب_ونكونديتيونال_بويلد_أنواع` | `catkin_pkg.package.Package.get_unconditional_build_types` | دالة |
| `كاتكين_بكج_باكاج_باكاج_فاليدات` | `catkin_pkg.package.Package.validate` | دالة |
| `كاتكين_بكج_باكاج_باكاج_هل_ميتاباكاج` | `catkin_pkg.package.Package.is_metapackage` | دالة |
| `كاتكين_بكج_باكاج_باكاج_يفالوات_كونديتيونس` | `catkin_pkg.package.Package.evaluate_conditions` | دالة |
| `كاتكين_بكج_باكاج_باكاج_يكسيستس_عند` | `catkin_pkg.package.package_exists_at` | دالة |
| `كاتكين_بكج_باكاج_باكاج_يملك_بويلدتول_ديبيند_عند_كاتكين` | `catkin_pkg.package.Package.has_buildtool_depend_on_catkin` | دالة |
| `كاتكين_بكج_باكاج_باكاج_يملك_ينفاليد_ميتاباكاج_ديبيندينسيس` | `catkin_pkg.package.Package.has_invalid_metapackage_dependencies` | دالة |
| `كاتكين_بكج_باكاج_بيرسون` | `catkin_pkg.package.Person` | دالة |
| `كاتكين_بكج_باكاج_بيرسون_فاليدات` | `catkin_pkg.package.Person.validate` | دالة |
| `كاتكين_بكج_باكاج_تيمبلاتيس_إنشاء_باكاج_فيليس` | `catkin_pkg.package_templates.create_package_files` | دالة |
| `كاتكين_بكج_باكاج_تيمبلاتيس_إنشاء_باكاج_كسمل` | `catkin_pkg.package_templates.create_package_xml` | دالة |
| `كاتكين_بكج_باكاج_تيمبلاتيس_إنشاء_كماكيليستس` | `catkin_pkg.package_templates.create_cmakelists` | دالة |
| `كاتكين_بكج_باكاج_تيمبلاتيس_اقرأ_تيمبلات_ملف` | `catkin_pkg.package_templates.read_template_file` | دالة |
| `كاتكين_بكج_باكاج_تيمبلاتيس_باكاج_تيمبلات` | `catkin_pkg.package_templates.PackageTemplate` | دالة |
| `كاتكين_بكج_باكاج_تيمبلاتيس_كاتكين_تيمبلات` | `catkin_pkg.package_templates.CatkinTemplate` | دالة |
| `كاتكين_بكج_باكاج_ديبيندينسي` | `catkin_pkg.package.Dependency` | دالة |
| `كاتكين_بكج_باكاج_ديبيندينسي_يفالوات_شرط` | `catkin_pkg.package.Dependency.evaluate_condition` | دالة |
| `كاتكين_بكج_باكاج_فيرسيون_بومب_فيرسيون` | `catkin_pkg.package_version.bump_version` | دالة |
| `كاتكين_بكج_باكاج_فيرسيون_جلب_فورثكومينج_لابيل` | `catkin_pkg.package_version.get_forthcoming_label` | دالة |
| `كاتكين_بكج_باكاج_فيرسيون_حدّث_تشانجيلوج_سيكتيونس` | `catkin_pkg.package_version.update_changelog_sections` | دالة |
| `كاتكين_بكج_باكاج_فيرسيون_حدّث_فيرسيونس` | `catkin_pkg.package_version.update_versions` | دالة |
| `كاتكين_بكج_باكاج_فيرسيون_رينام_سيكتيون` | `catkin_pkg.package_version.rename_section` | دالة |
| `كاتكين_بكج_باكاج_ليسينس` | `catkin_pkg.package.License` | دالة |
| `كاتكين_بكج_باكاج_ورل` | `catkin_pkg.package.Url` | دالة |
| `كاتكين_بكج_باكاج_يكسبورت` | `catkin_pkg.package.Export` | دالة |
| `كاتكين_بكج_باكاج_يكسبورت_يفالوات_شرط` | `catkin_pkg.package.Export.evaluate_condition` | دالة |
| `كاتكين_بكج_باكاج_يملك_روس_ستشيما_ريفيرينك` | `catkin_pkg.package.has_ros_schema_reference` | دالة |
| `كاتكين_بكج_باكاج_يملك_روس_ستشيما_ريفيرينك_نص` | `catkin_pkg.package.has_ros_schema_reference_string` | دالة |
| `كاتكين_بكج_باكاج_ينفاليد_باكاج` | `catkin_pkg.package.InvalidPackage` | دالة |
| `كاتكين_بكج_باكاجيس_جد_باكاج_باثس` | `catkin_pkg.packages.find_package_paths` | دالة |
| `كاتكين_بكج_باكاجيس_جد_باكاجيس` | `catkin_pkg.packages.find_packages` | دالة |
| `كاتكين_بكج_باكاجيس_جد_باكاجيس_الوينج_دوبليكاتيس` | `catkin_pkg.packages.find_packages_allowing_duplicates` | دالة |
| `كاتكين_بكج_باكاجيس_فيريفي_يكوال_باكاج_فيرسيونس` | `catkin_pkg.packages.verify_equal_package_versions` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_بيثون_ديستيناتيون` | `catkin_pkg.python_setup.get_package_python_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_بين_ديستيناتيون` | `catkin_pkg.python_setup.get_package_bin_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_تضمين_ديستيناتيون` | `catkin_pkg.python_setup.get_package_include_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_شار_ديستيناتيون` | `catkin_pkg.python_setup.get_package_share_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_ليب_ديستيناتيون` | `catkin_pkg.python_setup.get_package_lib_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_يتك_ديستيناتيون` | `catkin_pkg.python_setup.get_package_etc_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_بيثون_ديستيناتيون` | `catkin_pkg.python_setup.get_global_python_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_بين_ديستيناتيون` | `catkin_pkg.python_setup.get_global_bin_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_تضمين_ديستيناتيون` | `catkin_pkg.python_setup.get_global_include_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_شار_ديستيناتيون` | `catkin_pkg.python_setup.get_global_share_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_ليب_ديستيناتيون` | `catkin_pkg.python_setup.get_global_lib_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_ليبيكسيك_ديستيناتيون` | `catkin_pkg.python_setup.get_global_libexec_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_يتك_ديستيناتيون` | `catkin_pkg.python_setup.get_global_etc_destination` | دالة |
| `كاتكين_بكج_بيثون_سيتوب_جينيرات_ديستوتيلس_سيتوب` | `catkin_pkg.python_setup.generate_distutils_setup` | دالة |
| `كاتكين_بكج_تشانجيلوج_بروسيسيس_تشانجيلوج_تشيلدرين` | `catkin_pkg.changelog.processes_changelog_children` | دالة |
| `كاتكين_بكج_تشانجيلوج_بوبولات_تشانجيلوج_فروم_رست` | `catkin_pkg.changelog.populate_changelog_from_rst` | دالة |
| `كاتكين_بكج_تشانجيلوج_بوليت_قائمة` | `catkin_pkg.changelog.BulletList` | دالة |
| `كاتكين_بكج_تشانجيلوج_بوليت_قائمة_اس_تكست` | `catkin_pkg.changelog.BulletList.as_txt` | دالة |
| `كاتكين_بكج_تشانجيلوج_بوليت_قائمة_اس_رست` | `catkin_pkg.changelog.BulletList.as_rst` | دالة |
| `كاتكين_بكج_تشانجيلوج_بوليت_قائمة_بوليت_جينيراتور` | `catkin_pkg.changelog.BulletList.bullet_generator` | دالة |
| `كاتكين_بكج_تشانجيلوج_بوليت_قائمة_كلاس_فروم_دوكوتيلس` | `catkin_pkg.changelog.bullet_list_class_from_docutils` | دالة |
| `كاتكين_بكج_تشانجيلوج_ترانسيتيون` | `catkin_pkg.changelog.Transition` | دالة |
| `كاتكين_بكج_تشانجيلوج_تشانجيلوج` | `catkin_pkg.changelog.Changelog` | دالة |
| `كاتكين_بكج_تشانجيلوج_تشانجيلوج_أضف_فيرسيون_سيكتيون` | `catkin_pkg.changelog.Changelog.add_version_section` | دالة |
| `كاتكين_بكج_تشانجيلوج_تشانجيلوج_جلب_تاريخ_من_فيرسيون` | `catkin_pkg.changelog.Changelog.get_date_of_version` | دالة |
| `كاتكين_بكج_تشانجيلوج_تشانجيلوج_جلب_كونتينت_من_فيرسيون` | `catkin_pkg.changelog.Changelog.get_content_of_version` | دالة |
| `كاتكين_بكج_تشانجيلوج_تشانجيلوج_فوريتش_فيرسيون` | `catkin_pkg.changelog.Changelog.foreach_version` | دالة |
| `كاتكين_بكج_تشانجيلوج_جلب_تشانجيلوج_فروم_مسار` | `catkin_pkg.changelog.get_changelog_from_path` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_بريبيند_فيرسيون_كونتينت` | `catkin_pkg.changelog_generator.prepend_version_content` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_جلب_فورثكومينج_تشانجيس` | `catkin_pkg.changelog_generator.get_forthcoming_changes` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_جلب_فيرسيون_سيكتيون_باتيرن` | `catkin_pkg.changelog_generator.get_version_section_pattern` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_جلب_فيرسيون_سيكتيون_طابق` | `catkin_pkg.changelog_generator.get_version_section_match` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_جلب_فيرسيون_هيدلين` | `catkin_pkg.changelog_generator.get_version_headline` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_جلب_كل_تشانجيس` | `catkin_pkg.changelog_generator.get_all_changes` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_باكاج_هيدلين` | `catkin_pkg.changelog_generator.generate_package_headline` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_تشانجيلوج_ملف` | `catkin_pkg.changelog_generator.generate_changelog_file` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_تشانجيلوجس` | `catkin_pkg.changelog_generator.generate_changelogs` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_فيرسيون_بلوك` | `catkin_pkg.changelog_generator.generate_version_block` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_فيرسيون_كونتينت` | `catkin_pkg.changelog_generator.generate_version_content` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_فيرسيون_هيدلين` | `catkin_pkg.changelog_generator.generate_version_headline` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_حدّث_تشانجيلوج_ملف` | `catkin_pkg.changelog_generator.update_changelog_file` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_حدّث_تشانجيلوجس` | `catkin_pkg.changelog_generator.update_changelogs` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_ريبلاك_ريبوسيتوري_ريفيرينسيس` | `catkin_pkg.changelog_generator.replace_repository_references` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_صفّي_باكاج_تشانجيس` | `catkin_pkg.changelog_generator.filter_package_changes` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_تاج` | `catkin_pkg.changelog_generator_vcs.Tag` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جلب_فكس_كلينت` | `catkin_pkg.changelog_generator_vcs.get_vcs_client` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جيت_كلينت` | `catkin_pkg.changelog_generator_vcs.GitClient` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جيت_كلينت_جلب_تاجس` | `catkin_pkg.changelog_generator_vcs.GitClient.get_tags` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جيت_كلينت_جلب_سجل_ينتريس` | `catkin_pkg.changelog_generator_vcs.GitClient.get_log_entries` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جيت_كلينت_جلب_لاتيست_تاج_اسم` | `catkin_pkg.changelog_generator_vcs.GitClient.get_latest_tag_name` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جيت_كلينت_ريبلاك_ريبوسيتوري_ريفيرينسيس` | `catkin_pkg.changelog_generator_vcs.GitClient.replace_repository_references` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_سجل_ينتري` | `catkin_pkg.changelog_generator_vcs.LogEntry` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_سجل_ينتري_افيكتس_مسار` | `catkin_pkg.changelog_generator_vcs.LogEntry.affects_path` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_فكس_كلينت_أساس` | `catkin_pkg.changelog_generator_vcs.VcsClientBase` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_فكس_كلينت_أساس_جلب_تاجس` | `catkin_pkg.changelog_generator_vcs.VcsClientBase.get_tags` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_فكس_كلينت_أساس_جلب_سجل_ينتريس` | `catkin_pkg.changelog_generator_vcs.VcsClientBase.get_log_entries` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_فكس_كلينت_أساس_جلب_لاتيست_تاج_اسم` | `catkin_pkg.changelog_generator_vcs.VcsClientBase.get_latest_tag_name` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_فكس_كلينت_أساس_ريبلاك_ريبوسيتوري_ريفيرينسيس` | `catkin_pkg.changelog_generator_vcs.VcsClientBase.replace_repository_references` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_هج_كلينت` | `catkin_pkg.changelog_generator_vcs.HgClient` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_هج_كلينت_جلب_تاجس` | `catkin_pkg.changelog_generator_vcs.HgClient.get_tags` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_هج_كلينت_جلب_سجل_ينتريس` | `catkin_pkg.changelog_generator_vcs.HgClient.get_log_entries` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_هج_كلينت_جلب_لاتيست_تاج_اسم` | `catkin_pkg.changelog_generator_vcs.HgClient.get_latest_tag_name` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فيرسيون_فروم_تاج` | `catkin_pkg.changelog_generator.version_from_tag` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_مرتب_تاجس` | `catkin_pkg.changelog_generator.sorted_tags` | دالة |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_يسكاب_تريلينج_ونديرسكوريس` | `catkin_pkg.changelog_generator.escape_trailing_underscores` | دالة |
| `كاتكين_بكج_تشانجيلوج_دوبليكات_فيرسيونس_استثناء` | `catkin_pkg.changelog.DuplicateVersionsException` | دالة |
| `كاتكين_بكج_تشانجيلوج_ريفيرينك` | `catkin_pkg.changelog.Reference` | دالة |
| `كاتكين_بكج_تشانجيلوج_ريفيرينك_اس_تكست` | `catkin_pkg.changelog.Reference.as_txt` | دالة |
| `كاتكين_بكج_تشانجيلوج_ريفيرينك_اس_رست` | `catkin_pkg.changelog.Reference.as_rst` | دالة |
| `كاتكين_بكج_تشانجيلوج_ريفيرينك_فروم_دوكوتيلس` | `catkin_pkg.changelog.reference_from_docutils` | دالة |
| `كاتكين_بكج_تشانجيلوج_فيرسيون_اند_تاريخ_فروم_تيتل` | `catkin_pkg.changelog.version_and_date_from_title` | دالة |
| `كاتكين_بكج_تشانجيلوج_ميكسيد_نص` | `catkin_pkg.changelog.MixedText` | دالة |
| `كاتكين_بكج_تشانجيلوج_ميكسيد_نص_إلى_تكست` | `catkin_pkg.changelog.MixedText.to_txt` | دالة |
| `كاتكين_بكج_تشانجيلوج_ميكسيد_نص_فروم_دوكوتيلس` | `catkin_pkg.changelog.mixed_text_from_docutils` | دالة |
| `كاتكين_بكج_تشانجيلوج_ينفاليد_سيكتيون_تيتل` | `catkin_pkg.changelog.InvalidSectionTitle` | دالة |
| `كاتكين_بكج_توبولوجيكال_وردير_توبولوجيكال_وردير` | `catkin_pkg.topological_order.topological_order` | دالة |
| `كاتكين_بكج_توبولوجيكال_وردير_توبولوجيكال_وردير_باكاجيس` | `catkin_pkg.topological_order.topological_order_packages` | دالة |
| `كاتكين_بكج_تول_ديتيكتيون_جلب_بريفياوس_تول_وسيد_عند_ث_سباك` | `catkin_pkg.tool_detection.get_previous_tool_used_on_the_space` | دالة |
| `كاتكين_بكج_تول_ديتيكتيون_مارك_سباك_اس_بويلت_حسب` | `catkin_pkg.tool_detection.mark_space_as_built_by` | دالة |
| `كاتكين_بكج_تيرمينال_كولور_انسي` | `catkin_pkg.terminal_color.ansi` | دالة |
| `كاتكين_بكج_تيرمينال_كولور_ديسابل_ANSI_كولورس` | `catkin_pkg.terminal_color.disable_ANSI_colors` | دالة |
| `كاتكين_بكج_تيرمينال_كولور_سانيتيز` | `catkin_pkg.terminal_color.sanitize` | دالة |
| `كاتكين_بكج_تيرمينال_كولور_فمت` | `catkin_pkg.terminal_color.fmt` | دالة |
| `كاتكين_بكج_تيرمينال_كولور_كولور_تيمبلات` | `catkin_pkg.terminal_color.ColorTemplate` | دالة |
| `كاتكين_بكج_تيرمينال_كولور_ينابل_ANSI_كولورس` | `catkin_pkg.terminal_color.enable_ANSI_colors` | دالة |
| `كاتكين_بكج_جمّع_ديبيندينسي_جمّع_ديبيندينسي` | `catkin_pkg.group_dependency.GroupDependency` | دالة |
| `كاتكين_بكج_جمّع_ديبيندينسي_جمّع_ديبيندينسي_يفالوات_شرط` | `catkin_pkg.group_dependency.GroupDependency.evaluate_condition` | دالة |
| `كاتكين_بكج_جمّع_ديبيندينسي_جمّع_ديبيندينسي_يكستراكت_جمّع_ميمبيرس` | `catkin_pkg.group_dependency.GroupDependency.extract_group_members` | دالة |
| `كاتكين_بكج_جمّع_ميمبيرشيب_جمّع_ميمبيرشيب` | `catkin_pkg.group_membership.GroupMembership` | دالة |
| `كاتكين_بكج_جمّع_ميمبيرشيب_جمّع_ميمبيرشيب_يفالوات_شرط` | `catkin_pkg.group_membership.GroupMembership.evaluate_condition` | دالة |
| `كاتكين_بكج_روسباك_ريوردير_باثس` | `catkin_pkg.rospack.reorder_paths` | دالة |
| `كاتكين_بكج_شرط_يفالوات_شرط` | `catkin_pkg.condition.evaluate_condition` | دالة |
| `كاتكين_بكج_كلي_إنشاء_بكج_مين` | `catkin_pkg.cli.create_pkg.main` | دالة |
| `كاتكين_بكج_كلي_باكاج_فيرسيون_مين` | `catkin_pkg.cli.package_version.main` | دالة |
| `كاتكين_بكج_كلي_بريبار_ريليس_برومبت_كونتينوي` | `catkin_pkg.cli.prepare_release.prompt_continue` | دالة |
| `كاتكين_بكج_كلي_بريبار_ريليس_بوش_تشانجيس` | `catkin_pkg.cli.prepare_release.push_changes` | دالة |
| `كاتكين_بكج_كلي_بريبار_ريليس_تاج_ريبوسيتوري` | `catkin_pkg.cli.prepare_release.tag_repository` | دالة |
| `كاتكين_بكج_كلي_بريبار_ريليس_تري_ريبو_بوش` | `catkin_pkg.cli.prepare_release.try_repo_push` | دالة |
| `كاتكين_بكج_كلي_بريبار_ريليس_تشيك_كلين_وركينج_انسخ` | `catkin_pkg.cli.prepare_release.check_clean_working_copy` | دالة |
| `كاتكين_بكج_كلي_بريبار_ريليس_جلب_جيت_برانتش` | `catkin_pkg.cli.prepare_release.get_git_branch` | دالة |
| `كاتكين_بكج_كلي_بريبار_ريليس_جلب_جيت_ريموت` | `catkin_pkg.cli.prepare_release.get_git_remote` | دالة |
| `كاتكين_بكج_كلي_بريبار_ريليس_كوميت_فيليس` | `catkin_pkg.cli.prepare_release.commit_files` | دالة |
| `كاتكين_بكج_كلي_بريبار_ريليس_مين` | `catkin_pkg.cli.prepare_release.main` | دالة |
| `كاتكين_بكج_كلي_بريبار_ريليس_يملك_تشانجيس` | `catkin_pkg.cli.prepare_release.has_changes` | دالة |
| `كاتكين_بكج_كلي_تاج_تشانجيلوج_جلب_فورثكومينج_لابيل` | `catkin_pkg.cli.tag_changelog.get_forthcoming_label` | دالة |
| `كاتكين_بكج_كلي_تاج_تشانجيلوج_رينام_سيكتيون` | `catkin_pkg.cli.tag_changelog.rename_section` | دالة |
| `كاتكين_بكج_كلي_تاج_تشانجيلوج_مين` | `catkin_pkg.cli.tag_changelog.main` | دالة |
| `كاتكين_بكج_كلي_تيست_تشانجيلوج_مين` | `catkin_pkg.cli.test_changelog.main` | دالة |
| `كاتكين_بكج_كلي_جد_بكج_مين` | `catkin_pkg.cli.find_pkg.main` | دالة |
| `كاتكين_بكج_كلي_جينيرات_تشانجيلوج_برومبت_كونتينوي` | `catkin_pkg.cli.generate_changelog.prompt_continue` | دالة |
| `كاتكين_بكج_كلي_جينيرات_تشانجيلوج_مين` | `catkin_pkg.cli.generate_changelog.main` | دالة |
| `كاتكين_بكج_كلي_جينيرات_تشانجيلوج_مين_كاتشينج_رونتيم_خطأ` | `catkin_pkg.cli.generate_changelog.main_catching_runtime_error` | دالة |
| `كاتكين_بكج_كماك_جلب_ميتاباكاج_كماك_تيمبلات_مسار` | `catkin_pkg.cmake.get_metapackage_cmake_template_path` | دالة |
| `كاتكين_بكج_كماك_كونفيجور_ملف` | `catkin_pkg.cmake.configure_file` | دالة |
| `كاتكين_بكج_كماك_كونفيجور_نص` | `catkin_pkg.cmake.configure_string` | دالة |
| `كاتكين_بكج_ميتاباكاج_جلب_كماكيليستس_تكست` | `catkin_pkg.metapackage.get_cmakelists_txt` | دالة |
| `كاتكين_بكج_ميتاباكاج_جلب_يكسبيكتيد_كماكيليستس_تكست` | `catkin_pkg.metapackage.get_expected_cmakelists_txt` | دالة |
| `كاتكين_بكج_ميتاباكاج_فاليدات_ميتاباكاج` | `catkin_pkg.metapackage.validate_metapackage` | دالة |
| `كاتكين_بكج_ميتاباكاج_يملك_فاليد_كماكيليستس_تكست` | `catkin_pkg.metapackage.has_valid_cmakelists_txt` | دالة |
| `كاتكين_بكج_ميتاباكاج_يملك_كماكيليستس_تكست` | `catkin_pkg.metapackage.has_cmakelists_txt` | دالة |
| `كاتكين_بكج_ميتاباكاج_ينفاليد_ميتاباكاج` | `catkin_pkg.metapackage.InvalidMetapackage` | دالة |
| `كاتكين_بكج_وركسباسيس_جلب_سباسيس` | `catkin_pkg.workspaces.get_spaces` | دالة |
| `كاتكين_بكج_وركسباسيس_وردير_باثس` | `catkin_pkg.workspaces.order_paths` | دالة |
| `كاتكين_بكج_وركسباسيس_ينسور_وركسباك_ماركير` | `catkin_pkg.workspaces.ensure_workspace_marker` | دالة |
| `كاتكين_بكج_وركسباك_فكس_جلب_ريبوسيتوري_نوع` | `catkin_pkg.workspace_vcs.get_repository_type` | دالة |
| `كاتكين_بكج_وركسباك_فكس_فكس_ريموتيس` | `catkin_pkg.workspace_vcs.vcs_remotes` | دالة |
| `كاتكين_بكج_باكاج_باكاج_مانيفيست_فيلينام` | `catkin_pkg.package.PACKAGE_MANIFEST_FILENAME` | ثابت |
| `كاتكين_بكج_باكاج_تيمبلاتيس_باكاج_مانيفيست_فيلينام` | `catkin_pkg.package_templates.PACKAGE_MANIFEST_FILENAME` | ثابت |
| `كاتكين_بكج_باكاج_فيرسيون_فورثكومينج_LABEL` | `catkin_pkg.package_version.FORTHCOMING_LABEL` | ثابت |
| `كاتكين_بكج_باكاجيس_باكاج_مانيفيست_فيلينام` | `catkin_pkg.packages.PACKAGE_MANIFEST_FILENAME` | ثابت |
| `كاتكين_بكج_تشانجيلوج_تشانجيلوج_فيلينام` | `catkin_pkg.changelog.CHANGELOG_FILENAME` | ثابت |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_تشانجيلوج_فيلينام` | `catkin_pkg.changelog_generator.CHANGELOG_FILENAME` | ثابت |
| `كاتكين_بكج_تشانجيلوج_جينيراتور_فورثكومينج_LABEL` | `catkin_pkg.changelog_generator.FORTHCOMING_LABEL` | ثابت |
| `كاتكين_بكج_تول_ديتيكتيون_SPACE_BUILT_BY_ماركير_فيلينام` | `catkin_pkg.tool_detection.SPACE_BUILT_BY_MARKER_FILENAME` | ثابت |
| `كاتكين_بكج_كلي_بريبار_ريليس_باكاج_مانيفيست_فيلينام` | `catkin_pkg.cli.prepare_release.PACKAGE_MANIFEST_FILENAME` | ثابت |
| `كاتكين_بكج_كلي_بريبار_ريليس_تشانجيلوج_فيلينام` | `catkin_pkg.cli.prepare_release.CHANGELOG_FILENAME` | ثابت |
| `كاتكين_بكج_كلي_تاج_تشانجيلوج_تشانجيلوج_فيلينام` | `catkin_pkg.cli.tag_changelog.CHANGELOG_FILENAME` | ثابت |
| `كاتكين_بكج_كلي_تاج_تشانجيلوج_فورثكومينج_LABEL` | `catkin_pkg.cli.tag_changelog.FORTHCOMING_LABEL` | ثابت |
| `كاتكين_بكج_كلي_تيست_تشانجيلوج_تشانجيلوج_فيلينام` | `catkin_pkg.cli.test_changelog.CHANGELOG_FILENAME` | ثابت |
| `كاتكين_بكج_كلي_جينيرات_تشانجيلوج_تشانجيلوج_فيلينام` | `catkin_pkg.cli.generate_changelog.CHANGELOG_FILENAME` | ثابت |
| `كاتكين_بكج_ميتاباكاج_ديفينيتيون_URL` | `catkin_pkg.metapackage.DEFINITION_URL` | ثابت |
| `كاتكين_بكج_وركسباسيس_كاتكين_وركسباك_ماركير_FILE` | `catkin_pkg.workspaces.CATKIN_WORKSPACE_MARKER_FILE` | ثابت |
