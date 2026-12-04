"""مولّد تلقائياً — مكتبة catkin_pkg لـ APL.

مكتبة catkin_pkg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية catkin_pkg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CATKIN_PKG_FUNCS = {
    "كاتكين_بكج_باكاج_بارس_باكاج": "catkin_pkg.package.parse_package",
    "كاتكين_بكج_باكاج_بارس_باكاج_فور_ديستوتيلس": "catkin_pkg.package.parse_package_for_distutils",
    "كاتكين_بكج_باكاج_بارس_باكاج_نص": "catkin_pkg.package.parse_package_string",
    "كاتكين_بكج_باكاج_باكاج": "catkin_pkg.package.Package",
    "كاتكين_بكج_باكاج_باكاج_جلب_بويلد_نوع": "catkin_pkg.package.Package.get_build_type",
    "كاتكين_بكج_باكاج_باكاج_جلب_ونكونديتيونال_بويلد_أنواع": "catkin_pkg.package.Package.get_unconditional_build_types",
    "كاتكين_بكج_باكاج_باكاج_فاليدات": "catkin_pkg.package.Package.validate",
    "كاتكين_بكج_باكاج_باكاج_هل_ميتاباكاج": "catkin_pkg.package.Package.is_metapackage",
    "كاتكين_بكج_باكاج_باكاج_يفالوات_كونديتيونس": "catkin_pkg.package.Package.evaluate_conditions",
    "كاتكين_بكج_باكاج_باكاج_يكسيستس_عند": "catkin_pkg.package.package_exists_at",
    "كاتكين_بكج_باكاج_باكاج_يملك_بويلدتول_ديبيند_عند_كاتكين": "catkin_pkg.package.Package.has_buildtool_depend_on_catkin",
    "كاتكين_بكج_باكاج_باكاج_يملك_ينفاليد_ميتاباكاج_ديبيندينسيس": "catkin_pkg.package.Package.has_invalid_metapackage_dependencies",
    "كاتكين_بكج_باكاج_بيرسون": "catkin_pkg.package.Person",
    "كاتكين_بكج_باكاج_بيرسون_فاليدات": "catkin_pkg.package.Person.validate",
    "كاتكين_بكج_باكاج_تيمبلاتيس_إنشاء_باكاج_فيليس": "catkin_pkg.package_templates.create_package_files",
    "كاتكين_بكج_باكاج_تيمبلاتيس_إنشاء_باكاج_كسمل": "catkin_pkg.package_templates.create_package_xml",
    "كاتكين_بكج_باكاج_تيمبلاتيس_إنشاء_كماكيليستس": "catkin_pkg.package_templates.create_cmakelists",
    "كاتكين_بكج_باكاج_تيمبلاتيس_اقرأ_تيمبلات_ملف": "catkin_pkg.package_templates.read_template_file",
    "كاتكين_بكج_باكاج_تيمبلاتيس_باكاج_تيمبلات": "catkin_pkg.package_templates.PackageTemplate",
    "كاتكين_بكج_باكاج_تيمبلاتيس_كاتكين_تيمبلات": "catkin_pkg.package_templates.CatkinTemplate",
    "كاتكين_بكج_باكاج_ديبيندينسي": "catkin_pkg.package.Dependency",
    "كاتكين_بكج_باكاج_ديبيندينسي_يفالوات_شرط": "catkin_pkg.package.Dependency.evaluate_condition",
    "كاتكين_بكج_باكاج_فيرسيون_بومب_فيرسيون": "catkin_pkg.package_version.bump_version",
    "كاتكين_بكج_باكاج_فيرسيون_جلب_فورثكومينج_لابيل": "catkin_pkg.package_version.get_forthcoming_label",
    "كاتكين_بكج_باكاج_فيرسيون_حدّث_تشانجيلوج_سيكتيونس": "catkin_pkg.package_version.update_changelog_sections",
    "كاتكين_بكج_باكاج_فيرسيون_حدّث_فيرسيونس": "catkin_pkg.package_version.update_versions",
    "كاتكين_بكج_باكاج_فيرسيون_رينام_سيكتيون": "catkin_pkg.package_version.rename_section",
    "كاتكين_بكج_باكاج_ليسينس": "catkin_pkg.package.License",
    "كاتكين_بكج_باكاج_ورل": "catkin_pkg.package.Url",
    "كاتكين_بكج_باكاج_يكسبورت": "catkin_pkg.package.Export",
    "كاتكين_بكج_باكاج_يكسبورت_يفالوات_شرط": "catkin_pkg.package.Export.evaluate_condition",
    "كاتكين_بكج_باكاج_يملك_روس_ستشيما_ريفيرينك": "catkin_pkg.package.has_ros_schema_reference",
    "كاتكين_بكج_باكاج_يملك_روس_ستشيما_ريفيرينك_نص": "catkin_pkg.package.has_ros_schema_reference_string",
    "كاتكين_بكج_باكاج_ينفاليد_باكاج": "catkin_pkg.package.InvalidPackage",
    "كاتكين_بكج_باكاجيس_جد_باكاج_باثس": "catkin_pkg.packages.find_package_paths",
    "كاتكين_بكج_باكاجيس_جد_باكاجيس": "catkin_pkg.packages.find_packages",
    "كاتكين_بكج_باكاجيس_جد_باكاجيس_الوينج_دوبليكاتيس": "catkin_pkg.packages.find_packages_allowing_duplicates",
    "كاتكين_بكج_باكاجيس_فيريفي_يكوال_باكاج_فيرسيونس": "catkin_pkg.packages.verify_equal_package_versions",
    "كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_بيثون_ديستيناتيون": "catkin_pkg.python_setup.get_package_python_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_بين_ديستيناتيون": "catkin_pkg.python_setup.get_package_bin_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_تضمين_ديستيناتيون": "catkin_pkg.python_setup.get_package_include_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_شار_ديستيناتيون": "catkin_pkg.python_setup.get_package_share_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_ليب_ديستيناتيون": "catkin_pkg.python_setup.get_package_lib_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_باكاج_يتك_ديستيناتيون": "catkin_pkg.python_setup.get_package_etc_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_بيثون_ديستيناتيون": "catkin_pkg.python_setup.get_global_python_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_بين_ديستيناتيون": "catkin_pkg.python_setup.get_global_bin_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_تضمين_ديستيناتيون": "catkin_pkg.python_setup.get_global_include_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_شار_ديستيناتيون": "catkin_pkg.python_setup.get_global_share_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_ليب_ديستيناتيون": "catkin_pkg.python_setup.get_global_lib_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_ليبيكسيك_ديستيناتيون": "catkin_pkg.python_setup.get_global_libexec_destination",
    "كاتكين_بكج_بيثون_سيتوب_جلب_جلوبال_يتك_ديستيناتيون": "catkin_pkg.python_setup.get_global_etc_destination",
    "كاتكين_بكج_بيثون_سيتوب_جينيرات_ديستوتيلس_سيتوب": "catkin_pkg.python_setup.generate_distutils_setup",
    "كاتكين_بكج_تشانجيلوج_بروسيسيس_تشانجيلوج_تشيلدرين": "catkin_pkg.changelog.processes_changelog_children",
    "كاتكين_بكج_تشانجيلوج_بوبولات_تشانجيلوج_فروم_رست": "catkin_pkg.changelog.populate_changelog_from_rst",
    "كاتكين_بكج_تشانجيلوج_بوليت_قائمة": "catkin_pkg.changelog.BulletList",
    "كاتكين_بكج_تشانجيلوج_بوليت_قائمة_اس_تكست": "catkin_pkg.changelog.BulletList.as_txt",
    "كاتكين_بكج_تشانجيلوج_بوليت_قائمة_اس_رست": "catkin_pkg.changelog.BulletList.as_rst",
    "كاتكين_بكج_تشانجيلوج_بوليت_قائمة_بوليت_جينيراتور": "catkin_pkg.changelog.BulletList.bullet_generator",
    "كاتكين_بكج_تشانجيلوج_بوليت_قائمة_كلاس_فروم_دوكوتيلس": "catkin_pkg.changelog.bullet_list_class_from_docutils",
    "كاتكين_بكج_تشانجيلوج_ترانسيتيون": "catkin_pkg.changelog.Transition",
    "كاتكين_بكج_تشانجيلوج_تشانجيلوج": "catkin_pkg.changelog.Changelog",
    "كاتكين_بكج_تشانجيلوج_تشانجيلوج_أضف_فيرسيون_سيكتيون": "catkin_pkg.changelog.Changelog.add_version_section",
    "كاتكين_بكج_تشانجيلوج_تشانجيلوج_جلب_تاريخ_من_فيرسيون": "catkin_pkg.changelog.Changelog.get_date_of_version",
    "كاتكين_بكج_تشانجيلوج_تشانجيلوج_جلب_كونتينت_من_فيرسيون": "catkin_pkg.changelog.Changelog.get_content_of_version",
    "كاتكين_بكج_تشانجيلوج_تشانجيلوج_فوريتش_فيرسيون": "catkin_pkg.changelog.Changelog.foreach_version",
    "كاتكين_بكج_تشانجيلوج_جلب_تشانجيلوج_فروم_مسار": "catkin_pkg.changelog.get_changelog_from_path",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_بريبيند_فيرسيون_كونتينت": "catkin_pkg.changelog_generator.prepend_version_content",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_جلب_فورثكومينج_تشانجيس": "catkin_pkg.changelog_generator.get_forthcoming_changes",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_جلب_فيرسيون_سيكتيون_باتيرن": "catkin_pkg.changelog_generator.get_version_section_pattern",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_جلب_فيرسيون_سيكتيون_طابق": "catkin_pkg.changelog_generator.get_version_section_match",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_جلب_فيرسيون_هيدلين": "catkin_pkg.changelog_generator.get_version_headline",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_جلب_كل_تشانجيس": "catkin_pkg.changelog_generator.get_all_changes",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_باكاج_هيدلين": "catkin_pkg.changelog_generator.generate_package_headline",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_تشانجيلوج_ملف": "catkin_pkg.changelog_generator.generate_changelog_file",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_تشانجيلوجس": "catkin_pkg.changelog_generator.generate_changelogs",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_فيرسيون_بلوك": "catkin_pkg.changelog_generator.generate_version_block",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_فيرسيون_كونتينت": "catkin_pkg.changelog_generator.generate_version_content",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_جينيرات_فيرسيون_هيدلين": "catkin_pkg.changelog_generator.generate_version_headline",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_حدّث_تشانجيلوج_ملف": "catkin_pkg.changelog_generator.update_changelog_file",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_حدّث_تشانجيلوجس": "catkin_pkg.changelog_generator.update_changelogs",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_ريبلاك_ريبوسيتوري_ريفيرينسيس": "catkin_pkg.changelog_generator.replace_repository_references",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_صفّي_باكاج_تشانجيس": "catkin_pkg.changelog_generator.filter_package_changes",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_تاج": "catkin_pkg.changelog_generator_vcs.Tag",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جلب_فكس_كلينت": "catkin_pkg.changelog_generator_vcs.get_vcs_client",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جيت_كلينت": "catkin_pkg.changelog_generator_vcs.GitClient",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جيت_كلينت_جلب_تاجس": "catkin_pkg.changelog_generator_vcs.GitClient.get_tags",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جيت_كلينت_جلب_سجل_ينتريس": "catkin_pkg.changelog_generator_vcs.GitClient.get_log_entries",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جيت_كلينت_جلب_لاتيست_تاج_اسم": "catkin_pkg.changelog_generator_vcs.GitClient.get_latest_tag_name",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_جيت_كلينت_ريبلاك_ريبوسيتوري_ريفيرينسيس": "catkin_pkg.changelog_generator_vcs.GitClient.replace_repository_references",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_سجل_ينتري": "catkin_pkg.changelog_generator_vcs.LogEntry",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_سجل_ينتري_افيكتس_مسار": "catkin_pkg.changelog_generator_vcs.LogEntry.affects_path",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_فكس_كلينت_أساس": "catkin_pkg.changelog_generator_vcs.VcsClientBase",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_فكس_كلينت_أساس_جلب_تاجس": "catkin_pkg.changelog_generator_vcs.VcsClientBase.get_tags",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_فكس_كلينت_أساس_جلب_سجل_ينتريس": "catkin_pkg.changelog_generator_vcs.VcsClientBase.get_log_entries",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_فكس_كلينت_أساس_جلب_لاتيست_تاج_اسم": "catkin_pkg.changelog_generator_vcs.VcsClientBase.get_latest_tag_name",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_فكس_كلينت_أساس_ريبلاك_ريبوسيتوري_ريفيرينسيس": "catkin_pkg.changelog_generator_vcs.VcsClientBase.replace_repository_references",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_هج_كلينت": "catkin_pkg.changelog_generator_vcs.HgClient",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_هج_كلينت_جلب_تاجس": "catkin_pkg.changelog_generator_vcs.HgClient.get_tags",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_هج_كلينت_جلب_سجل_ينتريس": "catkin_pkg.changelog_generator_vcs.HgClient.get_log_entries",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فكس_هج_كلينت_جلب_لاتيست_تاج_اسم": "catkin_pkg.changelog_generator_vcs.HgClient.get_latest_tag_name",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فيرسيون_فروم_تاج": "catkin_pkg.changelog_generator.version_from_tag",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_مرتب_تاجس": "catkin_pkg.changelog_generator.sorted_tags",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_يسكاب_تريلينج_ونديرسكوريس": "catkin_pkg.changelog_generator.escape_trailing_underscores",
    "كاتكين_بكج_تشانجيلوج_دوبليكات_فيرسيونس_استثناء": "catkin_pkg.changelog.DuplicateVersionsException",
    "كاتكين_بكج_تشانجيلوج_ريفيرينك": "catkin_pkg.changelog.Reference",
    "كاتكين_بكج_تشانجيلوج_ريفيرينك_اس_تكست": "catkin_pkg.changelog.Reference.as_txt",
    "كاتكين_بكج_تشانجيلوج_ريفيرينك_اس_رست": "catkin_pkg.changelog.Reference.as_rst",
    "كاتكين_بكج_تشانجيلوج_ريفيرينك_فروم_دوكوتيلس": "catkin_pkg.changelog.reference_from_docutils",
    "كاتكين_بكج_تشانجيلوج_فيرسيون_اند_تاريخ_فروم_تيتل": "catkin_pkg.changelog.version_and_date_from_title",
    "كاتكين_بكج_تشانجيلوج_ميكسيد_نص": "catkin_pkg.changelog.MixedText",
    "كاتكين_بكج_تشانجيلوج_ميكسيد_نص_إلى_تكست": "catkin_pkg.changelog.MixedText.to_txt",
    "كاتكين_بكج_تشانجيلوج_ميكسيد_نص_فروم_دوكوتيلس": "catkin_pkg.changelog.mixed_text_from_docutils",
    "كاتكين_بكج_تشانجيلوج_ينفاليد_سيكتيون_تيتل": "catkin_pkg.changelog.InvalidSectionTitle",
    "كاتكين_بكج_توبولوجيكال_وردير_توبولوجيكال_وردير": "catkin_pkg.topological_order.topological_order",
    "كاتكين_بكج_توبولوجيكال_وردير_توبولوجيكال_وردير_باكاجيس": "catkin_pkg.topological_order.topological_order_packages",
    "كاتكين_بكج_تول_ديتيكتيون_جلب_بريفياوس_تول_وسيد_عند_ث_سباك": "catkin_pkg.tool_detection.get_previous_tool_used_on_the_space",
    "كاتكين_بكج_تول_ديتيكتيون_مارك_سباك_اس_بويلت_حسب": "catkin_pkg.tool_detection.mark_space_as_built_by",
    "كاتكين_بكج_تيرمينال_كولور_انسي": "catkin_pkg.terminal_color.ansi",
    "كاتكين_بكج_تيرمينال_كولور_ديسابل_ANSI_كولورس": "catkin_pkg.terminal_color.disable_ANSI_colors",
    "كاتكين_بكج_تيرمينال_كولور_سانيتيز": "catkin_pkg.terminal_color.sanitize",
    "كاتكين_بكج_تيرمينال_كولور_فمت": "catkin_pkg.terminal_color.fmt",
    "كاتكين_بكج_تيرمينال_كولور_كولور_تيمبلات": "catkin_pkg.terminal_color.ColorTemplate",
    "كاتكين_بكج_تيرمينال_كولور_ينابل_ANSI_كولورس": "catkin_pkg.terminal_color.enable_ANSI_colors",
    "كاتكين_بكج_جمّع_ديبيندينسي_جمّع_ديبيندينسي": "catkin_pkg.group_dependency.GroupDependency",
    "كاتكين_بكج_جمّع_ديبيندينسي_جمّع_ديبيندينسي_يفالوات_شرط": "catkin_pkg.group_dependency.GroupDependency.evaluate_condition",
    "كاتكين_بكج_جمّع_ديبيندينسي_جمّع_ديبيندينسي_يكستراكت_جمّع_ميمبيرس": "catkin_pkg.group_dependency.GroupDependency.extract_group_members",
    "كاتكين_بكج_جمّع_ميمبيرشيب_جمّع_ميمبيرشيب": "catkin_pkg.group_membership.GroupMembership",
    "كاتكين_بكج_جمّع_ميمبيرشيب_جمّع_ميمبيرشيب_يفالوات_شرط": "catkin_pkg.group_membership.GroupMembership.evaluate_condition",
    "كاتكين_بكج_روسباك_ريوردير_باثس": "catkin_pkg.rospack.reorder_paths",
    "كاتكين_بكج_شرط_يفالوات_شرط": "catkin_pkg.condition.evaluate_condition",
    "كاتكين_بكج_كلي_إنشاء_بكج_مين": "catkin_pkg.cli.create_pkg.main",
    "كاتكين_بكج_كلي_باكاج_فيرسيون_مين": "catkin_pkg.cli.package_version.main",
    "كاتكين_بكج_كلي_بريبار_ريليس_برومبت_كونتينوي": "catkin_pkg.cli.prepare_release.prompt_continue",
    "كاتكين_بكج_كلي_بريبار_ريليس_بوش_تشانجيس": "catkin_pkg.cli.prepare_release.push_changes",
    "كاتكين_بكج_كلي_بريبار_ريليس_تاج_ريبوسيتوري": "catkin_pkg.cli.prepare_release.tag_repository",
    "كاتكين_بكج_كلي_بريبار_ريليس_تري_ريبو_بوش": "catkin_pkg.cli.prepare_release.try_repo_push",
    "كاتكين_بكج_كلي_بريبار_ريليس_تشيك_كلين_وركينج_انسخ": "catkin_pkg.cli.prepare_release.check_clean_working_copy",
    "كاتكين_بكج_كلي_بريبار_ريليس_جلب_جيت_برانتش": "catkin_pkg.cli.prepare_release.get_git_branch",
    "كاتكين_بكج_كلي_بريبار_ريليس_جلب_جيت_ريموت": "catkin_pkg.cli.prepare_release.get_git_remote",
    "كاتكين_بكج_كلي_بريبار_ريليس_كوميت_فيليس": "catkin_pkg.cli.prepare_release.commit_files",
    "كاتكين_بكج_كلي_بريبار_ريليس_مين": "catkin_pkg.cli.prepare_release.main",
    "كاتكين_بكج_كلي_بريبار_ريليس_يملك_تشانجيس": "catkin_pkg.cli.prepare_release.has_changes",
    "كاتكين_بكج_كلي_تاج_تشانجيلوج_جلب_فورثكومينج_لابيل": "catkin_pkg.cli.tag_changelog.get_forthcoming_label",
    "كاتكين_بكج_كلي_تاج_تشانجيلوج_رينام_سيكتيون": "catkin_pkg.cli.tag_changelog.rename_section",
    "كاتكين_بكج_كلي_تاج_تشانجيلوج_مين": "catkin_pkg.cli.tag_changelog.main",
    "كاتكين_بكج_كلي_تيست_تشانجيلوج_مين": "catkin_pkg.cli.test_changelog.main",
    "كاتكين_بكج_كلي_جد_بكج_مين": "catkin_pkg.cli.find_pkg.main",
    "كاتكين_بكج_كلي_جينيرات_تشانجيلوج_برومبت_كونتينوي": "catkin_pkg.cli.generate_changelog.prompt_continue",
    "كاتكين_بكج_كلي_جينيرات_تشانجيلوج_مين": "catkin_pkg.cli.generate_changelog.main",
    "كاتكين_بكج_كلي_جينيرات_تشانجيلوج_مين_كاتشينج_رونتيم_خطأ": "catkin_pkg.cli.generate_changelog.main_catching_runtime_error",
    "كاتكين_بكج_كماك_جلب_ميتاباكاج_كماك_تيمبلات_مسار": "catkin_pkg.cmake.get_metapackage_cmake_template_path",
    "كاتكين_بكج_كماك_كونفيجور_ملف": "catkin_pkg.cmake.configure_file",
    "كاتكين_بكج_كماك_كونفيجور_نص": "catkin_pkg.cmake.configure_string",
    "كاتكين_بكج_ميتاباكاج_جلب_كماكيليستس_تكست": "catkin_pkg.metapackage.get_cmakelists_txt",
    "كاتكين_بكج_ميتاباكاج_جلب_يكسبيكتيد_كماكيليستس_تكست": "catkin_pkg.metapackage.get_expected_cmakelists_txt",
    "كاتكين_بكج_ميتاباكاج_فاليدات_ميتاباكاج": "catkin_pkg.metapackage.validate_metapackage",
    "كاتكين_بكج_ميتاباكاج_يملك_فاليد_كماكيليستس_تكست": "catkin_pkg.metapackage.has_valid_cmakelists_txt",
    "كاتكين_بكج_ميتاباكاج_يملك_كماكيليستس_تكست": "catkin_pkg.metapackage.has_cmakelists_txt",
    "كاتكين_بكج_ميتاباكاج_ينفاليد_ميتاباكاج": "catkin_pkg.metapackage.InvalidMetapackage",
    "كاتكين_بكج_وركسباسيس_جلب_سباسيس": "catkin_pkg.workspaces.get_spaces",
    "كاتكين_بكج_وركسباسيس_وردير_باثس": "catkin_pkg.workspaces.order_paths",
    "كاتكين_بكج_وركسباسيس_ينسور_وركسباك_ماركير": "catkin_pkg.workspaces.ensure_workspace_marker",
    "كاتكين_بكج_وركسباك_فكس_جلب_ريبوسيتوري_نوع": "catkin_pkg.workspace_vcs.get_repository_type",
    "كاتكين_بكج_وركسباك_فكس_فكس_ريموتيس": "catkin_pkg.workspace_vcs.vcs_remotes",
}

CATKIN_PKG_CONSTS = {
    "كاتكين_بكج_باكاج_باكاج_مانيفيست_فيلينام": "catkin_pkg.package.PACKAGE_MANIFEST_FILENAME",
    "كاتكين_بكج_باكاج_تيمبلاتيس_باكاج_مانيفيست_فيلينام": "catkin_pkg.package_templates.PACKAGE_MANIFEST_FILENAME",
    "كاتكين_بكج_باكاج_فيرسيون_فورثكومينج_LABEL": "catkin_pkg.package_version.FORTHCOMING_LABEL",
    "كاتكين_بكج_باكاجيس_باكاج_مانيفيست_فيلينام": "catkin_pkg.packages.PACKAGE_MANIFEST_FILENAME",
    "كاتكين_بكج_تشانجيلوج_تشانجيلوج_فيلينام": "catkin_pkg.changelog.CHANGELOG_FILENAME",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_تشانجيلوج_فيلينام": "catkin_pkg.changelog_generator.CHANGELOG_FILENAME",
    "كاتكين_بكج_تشانجيلوج_جينيراتور_فورثكومينج_LABEL": "catkin_pkg.changelog_generator.FORTHCOMING_LABEL",
    "كاتكين_بكج_تول_ديتيكتيون_SPACE_BUILT_BY_ماركير_فيلينام": "catkin_pkg.tool_detection.SPACE_BUILT_BY_MARKER_FILENAME",
    "كاتكين_بكج_كلي_بريبار_ريليس_باكاج_مانيفيست_فيلينام": "catkin_pkg.cli.prepare_release.PACKAGE_MANIFEST_FILENAME",
    "كاتكين_بكج_كلي_بريبار_ريليس_تشانجيلوج_فيلينام": "catkin_pkg.cli.prepare_release.CHANGELOG_FILENAME",
    "كاتكين_بكج_كلي_تاج_تشانجيلوج_تشانجيلوج_فيلينام": "catkin_pkg.cli.tag_changelog.CHANGELOG_FILENAME",
    "كاتكين_بكج_كلي_تاج_تشانجيلوج_فورثكومينج_LABEL": "catkin_pkg.cli.tag_changelog.FORTHCOMING_LABEL",
    "كاتكين_بكج_كلي_تيست_تشانجيلوج_تشانجيلوج_فيلينام": "catkin_pkg.cli.test_changelog.CHANGELOG_FILENAME",
    "كاتكين_بكج_كلي_جينيرات_تشانجيلوج_تشانجيلوج_فيلينام": "catkin_pkg.cli.generate_changelog.CHANGELOG_FILENAME",
    "كاتكين_بكج_ميتاباكاج_ديفينيتيون_URL": "catkin_pkg.metapackage.DEFINITION_URL",
    "كاتكين_بكج_وركسباسيس_كاتكين_وركسباك_ماركير_FILE": "catkin_pkg.workspaces.CATKIN_WORKSPACE_MARKER_FILE",
}

IMPORT_MODULES = ['catkin_pkg', 'catkin_pkg.changelog', 'catkin_pkg.changelog_generator', 'catkin_pkg.changelog_generator_vcs', 'catkin_pkg.cli.create_pkg', 'catkin_pkg.cli.find_pkg', 'catkin_pkg.cli.generate_changelog', 'catkin_pkg.cli.package_version', 'catkin_pkg.cli.prepare_release', 'catkin_pkg.cli.tag_changelog', 'catkin_pkg.cli.test_changelog', 'catkin_pkg.cmake', 'catkin_pkg.condition', 'catkin_pkg.group_dependency', 'catkin_pkg.group_membership', 'catkin_pkg.metapackage', 'catkin_pkg.package', 'catkin_pkg.package_templates', 'catkin_pkg.package_version', 'catkin_pkg.packages', 'catkin_pkg.python_setup', 'catkin_pkg.rospack', 'catkin_pkg.terminal_color', 'catkin_pkg.tool_detection', 'catkin_pkg.topological_order', 'catkin_pkg.workspace_vcs', 'catkin_pkg.workspaces']
IMPORT_CHECK = r"(?<![\w.])(?:catkin_pkg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CATKIN_PKG_HELP = [
    "# catkin_pkg - مكتبة catkin_pkg للغة APL",
]

_CATKIN_PKG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _catkin_pkg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CATKIN_PKG_CONSTS:
        return CATKIN_PKG_CONSTS[word]
    if word in CATKIN_PKG_FUNCS:
        return CATKIN_PKG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CATKIN_PKG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CATKIN_PKG_TOKEN.sub(_catkin_pkg_replace, text)
