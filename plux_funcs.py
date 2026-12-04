"""مولّد تلقائياً — مكتبة plux لـ APL.

مكتبة plux للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plux، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLUX_FUNCS = {
    "بلوكس_بويلد_إعداد_اقرأ_بلوكس_إعداد_فروم_وركدير": "plux.build.config.read_plux_config_from_workdir",
    "بلوكس_بويلد_إعداد_بارس_بيبروجيكت_تومل": "plux.build.config.parse_pyproject_toml",
    "بلوكس_بويلد_إعداد_بلوكس_كونفيجوراتيون": "plux.build.config.PluxConfiguration",
    "بلوكس_بويلد_إعداد_بلوكس_كونفيجوراتيون_ميرج": "plux.build.config.PluxConfiguration.merge",
    "بلوكس_بويلد_إعداد_بويلد_باكيند": "plux.build.config.BuildBackend",
    "بلوكس_بويلد_إعداد_حمّل_بيبروجيكت_تومل": "plux.build.config.load_pyproject_toml",
    "بلوكس_بويلد_إعداد_ديتيرمين_بويلد_باكيند_فروم_إعداد": "plux.build.config.determine_build_backend_from_config",
    "بلوكس_بويلد_إعداد_ديتيرمين_بويلد_باكيند_فروم_بيبروجيكت_إعداد": "plux.build.config.determine_build_backend_from_pyproject_config",
    "بلوكس_بويلد_إعداد_ينتريبوينت_بويلد_نمط": "plux.build.config.EntrypointBuildMode",
    "بلوكس_بويلد_بروجيكت_بروجيكت": "plux.build.project.Project",
    "بلوكس_بويلد_بروجيكت_بروجيكت_إنشاء_باكاج_فيندير": "plux.build.project.Project.create_package_finder",
    "بلوكس_بويلد_بروجيكت_بروجيكت_إنشاء_بلوجين_فهرس_بويلدير": "plux.build.project.Project.create_plugin_index_builder",
    "بلوكس_بويلد_بروجيكت_بروجيكت_اقرأ_ستاتيك_بلوكس_إعداد": "plux.build.project.Project.read_static_plux_config",
    "بلوكس_بويلد_بروجيكت_بروجيكت_بويلد_ينتريبوينتس": "plux.build.project.Project.build_entrypoints",
    "بلوكس_بويلد_بروجيكت_بروجيكت_جد_بلوكس_فهرس_ملف": "plux.build.project.Project.find_plux_index_file",
    "بلوكس_بويلد_بروجيكت_بروجيكت_جد_ينتري_بوينت_ملف": "plux.build.project.Project.find_entry_point_file",
    "بلوكس_بويلد_ديسكوفيري_باكاج_فيندير": "plux.build.discovery.PackageFinder",
    "بلوكس_بويلد_ديسكوفيري_باكاج_فيندير_جد_باكاجيس": "plux.build.discovery.PackageFinder.find_packages",
    "بلوكس_بويلد_ديسكوفيري_بلوجين_فروم_باكاج_فيندير": "plux.build.discovery.PluginFromPackageFinder",
    "بلوكس_بويلد_ديسكوفيري_بلوجين_فروم_باكاج_فيندير_جد_بلوجينس": "plux.build.discovery.PluginFromPackageFinder.find_plugins",
    "بلوكس_بويلد_ديسكوفيري_سيمبل_باكاج_فيندير": "plux.build.discovery.SimplePackageFinder",
    "بلوكس_بويلد_ديسكوفيري_سيمبل_باكاج_فيندير_جد_باكاجيس": "plux.build.discovery.SimplePackageFinder.find_packages",
    "بلوكس_بويلد_ديسكوفيري_صفّي": "plux.build.discovery.Filter",
    "بلوكس_بويلد_ديسكوفيري_طابق_كل_صفّي": "plux.build.discovery.MatchAllFilter",
    "بلوكس_بويلد_ديسكوفيري_مودول_سكانينج_بلوجين_فيندير": "plux.build.discovery.ModuleScanningPluginFinder",
    "بلوكس_بويلد_ديسكوفيري_مودول_سكانينج_بلوجين_فيندير_جد_بلوجينس": "plux.build.discovery.ModuleScanningPluginFinder.find_plugins",
    "بلوكس_بويلد_سيتوبتولس_إنشاء_بلوجين_فهرس_بويلدير": "plux.build.setuptools.create_plugin_index_builder",
    "بلوكس_بويلد_سيتوبتولس_اقرأ_بلوكس_كونفيجوراتيون": "plux.build.setuptools.read_plux_configuration",
    "بلوكس_بويلد_سيتوبتولس_باتش_يج_معلومات_كوماند": "plux.build.setuptools.patch_egg_info_command",
    "بلوكس_بويلد_سيتوبتولس_باتش_يديتابل_وهيل_كوماند": "plux.build.setuptools.patch_editable_wheel_command",
    "بلوكس_بويلد_سيتوبتولس_باكاج_مسار_بلوجين_فيندير": "plux.build.setuptools.PackagePathPluginFinder",
    "بلوكس_بويلد_سيتوبتولس_بلوجينس": "plux.build.setuptools.plugins",
    "بلوكس_بويلد_سيتوبتولس_بلوجينس_شغّل": "plux.build.setuptools.plugins.run",
    "بلوكس_بويلد_سيتوبتولس_بلوجينس_فيناليز_خيارات": "plux.build.setuptools.plugins.finalize_options",
    "بلوكس_بويلد_سيتوبتولس_بلوجينس_ينيتياليز_خيارات": "plux.build.setuptools.plugins.initialize_options",
    "بلوكس_بويلد_سيتوبتولس_جد_بلوجينس": "plux.build.setuptools.find_plugins",
    "بلوكس_بويلد_سيتوبتولس_جد_يج_معلومات_دير": "plux.build.setuptools.find_egg_info_dir",
    "بلوكس_بويلد_سيتوبتولس_جلب_بلوكس_جسون_مسار": "plux.build.setuptools.get_plux_json_path",
    "بلوكس_بويلد_سيتوبتولس_جلب_ديستريبوتيون_فروم_وركدير": "plux.build.setuptools.get_distribution_from_workdir",
    "بلوكس_بويلد_سيتوبتولس_حدّث_ينتريبوينتس": "plux.build.setuptools.update_entrypoints",
    "بلوكس_بويلد_سيتوبتولس_حمّل_بلوكس_ينتريبوينتس": "plux.build.setuptools.load_plux_entrypoints",
    "بلوكس_بويلد_سيتوبتولس_حمّل_ينتري_بوينتس": "plux.build.setuptools.load_entry_points",
    "بلوكس_بويلد_سيتوبتولس_ديستريبوتيون_باكاج_فيندير": "plux.build.setuptools.DistributionPackageFinder",
    "بلوكس_بويلد_سيتوبتولس_ديستريبوتيون_باكاج_فيندير_جد_باكاجيس": "plux.build.setuptools.DistributionPackageFinder.find_packages",
    "بلوكس_بويلد_سيتوبتولس_ديستريبوتيون_باكاج_فيندير_صفّي_باكاجيس": "plux.build.setuptools.DistributionPackageFinder.filter_packages",
    "بلوكس_بويلد_سيتوبتولس_سيتوبتولس_باكاج_فيندير": "plux.build.setuptools.SetuptoolsPackageFinder",
    "بلوكس_بويلد_سيتوبتولس_سيتوبتولس_باكاج_فيندير_جد_باكاجيس": "plux.build.setuptools.SetuptoolsPackageFinder.find_packages",
    "بلوكس_بويلد_سيتوبتولس_سيتوبتولس_بروجيكت": "plux.build.setuptools.SetuptoolsProject",
    "بلوكس_بويلد_سيتوبتولس_سيتوبتولس_بروجيكت_إنشاء_باكاج_فيندير": "plux.build.setuptools.SetuptoolsProject.create_package_finder",
    "بلوكس_بويلد_سيتوبتولس_سيتوبتولس_بروجيكت_إنشاء_بلوجين_فهرس_بويلدير": "plux.build.setuptools.SetuptoolsProject.create_plugin_index_builder",
    "بلوكس_بويلد_سيتوبتولس_سيتوبتولس_بروجيكت_بويلد_ينتريبوينتس": "plux.build.setuptools.SetuptoolsProject.build_entrypoints",
    "بلوكس_بويلد_سيتوبتولس_سيتوبتولس_بروجيكت_جد_بلوكس_فهرس_ملف": "plux.build.setuptools.SetuptoolsProject.find_plux_index_file",
    "بلوكس_بويلد_سيتوبتولس_سيتوبتولس_بروجيكت_جد_ينتري_بوينت_ملف": "plux.build.setuptools.SetuptoolsProject.find_entry_point_file",
    "بلوكس_بويلد_سيتوبتولس_ينتري_بوينتس_فروم_يج_معلومات": "plux.build.setuptools.entry_points_from_egg_info",
    "بلوكس_بويلد_فهرس_بلوجين_فهرس_بويلدير": "plux.build.index.PluginIndexBuilder",
    "بلوكس_بويلد_فهرس_بلوجين_فهرس_بويلدير_اكتب": "plux.build.index.PluginIndexBuilder.write",
    "بلوكس_بويلد_فهرس_بلوجين_فهرس_بويلدير_كونفيرت_إلى_نيستيد_ينتري_بوينت_قاموس": "plux.build.index.PluginIndexBuilder.convert_to_nested_entry_point_dict",
    "بلوكس_رونتيم_ذاكرة_مؤقتة_جلب_وسير_ذاكرة_مؤقتة_دير": "plux.runtime.cache.get_user_cache_dir",
    "بلوكس_رونتيم_ذاكرة_مؤقتة_ينتري_بوينتس_ذاكرة_مؤقتة": "plux.runtime.cache.EntryPointsCache",
    "بلوكس_رونتيم_ذاكرة_مؤقتة_ينتري_بوينتس_ذاكرة_مؤقتة_جلب_ينتري_بوينتس": "plux.runtime.cache.EntryPointsCache.get_entry_points",
    "بلوكس_رونتيم_ذاكرة_مؤقتة_ينتري_بوينتس_ذاكرة_مؤقتة_ينستانك": "plux.runtime.cache.EntryPointsCache.instance",
    "بلوكس_رونتيم_ريسولف_ميتاداتا_بلوجين_فيندير": "plux.runtime.resolve.MetadataPluginFinder",
    "بلوكس_رونتيم_ريسولف_ميتاداتا_بلوجين_فيندير_إلى_بلوجين_سبيك": "plux.runtime.resolve.MetadataPluginFinder.to_plugin_spec",
    "بلوكس_رونتيم_ريسولف_ميتاداتا_بلوجين_فيندير_جد_بلوجينس": "plux.runtime.resolve.MetadataPluginFinder.find_plugins",
    "بلوكس_رونتيم_صفّي_بلوجين_سبيك_ماتشير": "plux.runtime.filter.PluginSpecMatcher",
    "بلوكس_رونتيم_صفّي_بلوجين_سبيك_ماتشير_مطابقات": "plux.runtime.filter.PluginSpecMatcher.matches",
    "بلوكس_رونتيم_صفّي_بلوجين_صفّي": "plux.runtime.filter.PluginFilter",
    "بلوكس_رونتيم_صفّي_ماتشينج_بلوجين_صفّي": "plux.runtime.filter.MatchingPluginFilter",
    "بلوكس_رونتيم_صفّي_ماتشينج_بلوجين_صفّي_أضف_يكسكلوسيون": "plux.runtime.filter.MatchingPluginFilter.add_exclusion",
    "بلوكس_رونتيم_ماناجير_بلوجين_كونتينير": "plux.runtime.manager.PluginContainer",
    "بلوكس_رونتيم_ماناجير_بلوجين_ليفيسيكل_نوتيفير_ميكسين": "plux.runtime.manager.PluginLifecycleNotifierMixin",
    "بلوكس_رونتيم_ماناجير_بلوجين_ماناجير": "plux.runtime.manager.PluginManager",
    "بلوكس_رونتيم_ماناجير_بلوجين_ماناجير_أضف_ليستينير": "plux.runtime.manager.PluginManager.add_listener",
    "بلوكس_رونتيم_ماناجير_بلوجين_ماناجير_جلب_كونتينير": "plux.runtime.manager.PluginManager.get_container",
    "بلوكس_رونتيم_ماناجير_بلوجين_ماناجير_حمّل": "plux.runtime.manager.PluginManager.load",
    "بلوكس_رونتيم_ماناجير_بلوجين_ماناجير_حمّل_كل": "plux.runtime.manager.PluginManager.load_all",
    "بلوكس_رونتيم_ماناجير_بلوجين_ماناجير_قائمة_بلوجين_سبيكس": "plux.runtime.manager.PluginManager.list_plugin_specs",
    "بلوكس_رونتيم_ماناجير_بلوجين_ماناجير_قائمة_كونتينيرس": "plux.runtime.manager.PluginManager.list_containers",
    "بلوكس_رونتيم_ماناجير_بلوجين_ماناجير_قائمة_ناميس": "plux.runtime.manager.PluginManager.list_names",
    "بلوكس_رونتيم_ماناجير_بلوجين_ماناجير_هل_لوديد": "plux.runtime.manager.PluginManager.is_loaded",
    "بلوكس_رونتيم_ماناجير_بلوجين_ماناجير_يكسيستس": "plux.runtime.manager.PluginManager.exists",
    "بلوكس_رونتيم_ميتاداتا_بارس_ينتري_بوينتس_نص": "plux.runtime.metadata.parse_entry_points_text",
    "بلوكس_رونتيم_ميتاداتا_بويلد_ينتري_بوينت_فهرس": "plux.runtime.metadata.build_entry_point_index",
    "بلوكس_رونتيم_ميتاداتا_ريسولف_ديستريبوتيون_ينفورماتيون": "plux.runtime.metadata.resolve_distribution_information",
    "بلوكس_رونتيم_ميتاداتا_ريسولف_ينتري_بوينتس": "plux.runtime.metadata.resolve_entry_points",
    "بلوكس_رونتيم_ميتاداتا_سيرياليز_ينتري_بوينتس_نص": "plux.runtime.metadata.serialize_entry_points_text",
    "بلوكس_رونتيم_ميتاداتا_ميتاداتا_باكاجيس_ديستريبوتيونس": "plux.runtime.metadata.metadata_packages_distributions",
    "بلوكس_رونتيم_ميتاداتا_ميتاداتا_ينتري_بوينتس_ريسولفير": "plux.runtime.metadata.MetadataEntryPointsResolver",
    "بلوكس_رونتيم_ميتاداتا_ميتاداتا_ينتري_بوينتس_ريسولفير_جلب_ينتري_بوينتس": "plux.runtime.metadata.MetadataEntryPointsResolver.get_entry_points",
    "بلوكس_رونتيم_ميتاداتا_ينتري_بوينتس_ريسولفير": "plux.runtime.metadata.EntryPointsResolver",
    "بلوكس_رونتيم_ميتاداتا_ينتري_بوينتس_ريسولفير_جلب_ينتري_بوينتس": "plux.runtime.metadata.EntryPointsResolver.get_entry_points",
    "بلوكس_رونتيم_ميتاداتا_ينتري_بوينتس_فروم_ميتاداتا_مسار": "plux.runtime.metadata.entry_points_from_metadata_path",
    "بلوكس_كلي_كلي_ديسكوفير": "plux.cli.cli.discover",
    "بلوكس_كلي_كلي_ريسولف": "plux.cli.cli.resolve",
    "بلوكس_كلي_كلي_شو": "plux.cli.cli.show",
    "بلوكس_كلي_كلي_مين": "plux.cli.cli.main",
    "بلوكس_كلي_كلي_ينتريبوينتس": "plux.cli.cli.entrypoints",
    "بلوكس_كور_بلوجين_بلوجين": "plux.core.plugin.Plugin",
    "بلوكس_كور_بلوجين_بلوجين_2": "plux.core.plugin.plugin",
    "بلوكس_كور_بلوجين_بلوجين_استثناء": "plux.core.plugin.PluginException",
    "بلوكس_كور_بلوجين_بلوجين_حمّل": "plux.core.plugin.Plugin.load",
    "بلوكس_كور_بلوجين_بلوجين_ديسابليد": "plux.core.plugin.PluginDisabled",
    "بلوكس_كور_بلوجين_بلوجين_سبيك": "plux.core.plugin.PluginSpec",
    "بلوكس_كور_بلوجين_بلوجين_سبيك_ريسولفير": "plux.core.plugin.PluginSpecResolver",
    "بلوكس_كور_بلوجين_بلوجين_سبيك_ريسولفير_ريسولف": "plux.core.plugin.PluginSpecResolver.resolve",
    "بلوكس_كور_بلوجين_بلوجين_شاولد_حمّل": "plux.core.plugin.Plugin.should_load",
    "بلوكس_كور_بلوجين_بلوجين_فيندير": "plux.core.plugin.PluginFinder",
    "بلوكس_كور_بلوجين_بلوجين_فيندير_جد_بلوجينس": "plux.core.plugin.PluginFinder.find_plugins",
    "بلوكس_كور_بلوجين_بلوجين_ليفيسيكل_ليستينير": "plux.core.plugin.PluginLifecycleListener",
    "بلوكس_كور_بلوجين_بلوجين_ليفيسيكل_ليستينير_عند_حمّل_استثناء": "plux.core.plugin.PluginLifecycleListener.on_load_exception",
    "بلوكس_كور_بلوجين_بلوجين_ليفيسيكل_ليستينير_عند_حمّل_بعد": "plux.core.plugin.PluginLifecycleListener.on_load_after",
    "بلوكس_كور_بلوجين_بلوجين_ليفيسيكل_ليستينير_عند_حمّل_قبل": "plux.core.plugin.PluginLifecycleListener.on_load_before",
    "بلوكس_كور_بلوجين_بلوجين_ليفيسيكل_ليستينير_عند_ريسولف_استثناء": "plux.core.plugin.PluginLifecycleListener.on_resolve_exception",
    "بلوكس_كور_بلوجين_بلوجين_ليفيسيكل_ليستينير_عند_ريسولف_بعد": "plux.core.plugin.PluginLifecycleListener.on_resolve_after",
    "بلوكس_كور_بلوجين_بلوجين_ليفيسيكل_ليستينير_عند_ينيت_استثناء": "plux.core.plugin.PluginLifecycleListener.on_init_exception",
    "بلوكس_كور_بلوجين_بلوجين_ليفيسيكل_ليستينير_عند_ينيت_بعد": "plux.core.plugin.PluginLifecycleListener.on_init_after",
    "بلوكس_كور_بلوجين_فونكتيون_بلوجين": "plux.core.plugin.FunctionPlugin",
    "بلوكس_كور_بلوجين_فونكتيون_بلوجين_حمّل": "plux.core.plugin.FunctionPlugin.load",
    "بلوكس_كور_بلوجين_فونكتيون_بلوجين_شاولد_حمّل": "plux.core.plugin.FunctionPlugin.should_load",
    "بلوكس_كور_بلوجين_كومبوسيت_بلوجين_ليفيسيكل_ليستينير": "plux.core.plugin.CompositePluginLifecycleListener",
    "بلوكس_كور_بلوجين_كومبوسيت_بلوجين_ليفيسيكل_ليستينير_أضف_ليستينير": "plux.core.plugin.CompositePluginLifecycleListener.add_listener",
    "بلوكس_كور_بلوجين_كومبوسيت_بلوجين_ليفيسيكل_ليستينير_عند_حمّل_استثناء": "plux.core.plugin.CompositePluginLifecycleListener.on_load_exception",
    "بلوكس_كور_بلوجين_كومبوسيت_بلوجين_ليفيسيكل_ليستينير_عند_حمّل_بعد": "plux.core.plugin.CompositePluginLifecycleListener.on_load_after",
    "بلوكس_كور_بلوجين_كومبوسيت_بلوجين_ليفيسيكل_ليستينير_عند_حمّل_قبل": "plux.core.plugin.CompositePluginLifecycleListener.on_load_before",
    "بلوكس_كور_بلوجين_كومبوسيت_بلوجين_ليفيسيكل_ليستينير_عند_ريسولف_استثناء": "plux.core.plugin.CompositePluginLifecycleListener.on_resolve_exception",
    "بلوكس_كور_بلوجين_كومبوسيت_بلوجين_ليفيسيكل_ليستينير_عند_ريسولف_بعد": "plux.core.plugin.CompositePluginLifecycleListener.on_resolve_after",
    "بلوكس_كور_بلوجين_كومبوسيت_بلوجين_ليفيسيكل_ليستينير_عند_ينيت_استثناء": "plux.core.plugin.CompositePluginLifecycleListener.on_init_exception",
    "بلوكس_كور_بلوجين_كومبوسيت_بلوجين_ليفيسيكل_ليستينير_عند_ينيت_بعد": "plux.core.plugin.CompositePluginLifecycleListener.on_init_after",
    "بلوكس_كور_ينتريبوينت_إلى_ينتري_بوينت_قاموس": "plux.core.entrypoint.to_entry_point_dict",
    "بلوكس_كور_ينتريبوينت_ديسكوفير_ينتري_بوينتس": "plux.core.entrypoint.discover_entry_points",
    "بلوكس_كور_ينتريبوينت_سبيك_إلى_ينتري_بوينت": "plux.core.entrypoint.spec_to_entry_point",
    "بلوكس_كور_ينتريبوينت_ينتري_بوينت": "plux.core.entrypoint.EntryPoint",
}

PLUX_CONSTS = {
}

IMPORT_MODULES = ['plux', 'plux.build.config', 'plux.build.discovery', 'plux.build.index', 'plux.build.project', 'plux.build.setuptools', 'plux.cli.cli', 'plux.core.entrypoint', 'plux.core.plugin', 'plux.runtime.cache', 'plux.runtime.filter', 'plux.runtime.manager', 'plux.runtime.metadata', 'plux.runtime.resolve']
IMPORT_CHECK = r"(?<![\w.])(?:plux)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLUX_HELP = [
    "# plux - مكتبة plux للغة APL",
]

_PLUX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plux_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLUX_CONSTS:
        return PLUX_CONSTS[word]
    if word in PLUX_FUNCS:
        return PLUX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLUX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLUX_TOKEN.sub(_plux_replace, text)
