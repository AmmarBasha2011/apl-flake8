"""مولّد تلقائياً — مكتبة flake8 لـ APL.

فحص الكود.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_FUNCS = {
    "فليك8_إحصاءات_إحصاءات": "flake8.statistics.Statistics",
    "فليك8_إحصاءات_إحصاءات_إحصاءات_فور": "flake8.statistics.Statistics.statistics_for",
    "فليك8_إحصاءات_إحصاءات_خطأ_كوديس": "flake8.statistics.Statistics.error_codes",
    "فليك8_إحصاءات_إحصاءات_ريكورد": "flake8.statistics.Statistics.record",
    "فليك8_إحصاءات_ستاتيستيك": "flake8.statistics.Statistic",
    "فليك8_إحصاءات_ستاتيستيك_إنشاء_فروم": "flake8.statistics.Statistic.create_from",
    "فليك8_إحصاءات_ستاتيستيك_ينكريمينت": "flake8.statistics.Statistic.increment",
    "فليك8_إحصاءات_مفتاح": "flake8.statistics.Key",
    "فليك8_إحصاءات_مفتاح_إنشاء_فروم": "flake8.statistics.Key.create_from",
    "فليك8_إحصاءات_مفتاح_مطابقات": "flake8.statistics.Key.matches",
    "فليك8_ابي_ليجاسي_جلب_ستيل_جويد": "flake8.api.legacy.get_style_guide",
    "فليك8_ابي_ليجاسي_ريبورت": "flake8.api.legacy.Report",
    "فليك8_ابي_ليجاسي_ريبورت_جلب_إحصاءات": "flake8.api.legacy.Report.get_statistics",
    "فليك8_ابي_ليجاسي_ستيل_جويد": "flake8.api.legacy.StyleGuide",
    "فليك8_ابي_ليجاسي_ستيل_جويد_تشيك_فيليس": "flake8.api.legacy.StyleGuide.check_files",
    "فليك8_ابي_ليجاسي_ستيل_جويد_يكسكلوديد": "flake8.api.legacy.StyleGuide.excluded",
    "فليك8_ابي_ليجاسي_ستيل_جويد_ينبوت_ملف": "flake8.api.legacy.StyleGuide.input_file",
    "فليك8_ابي_ليجاسي_ستيل_جويد_ينيت_ريبورت": "flake8.api.legacy.StyleGuide.init_report",
    "فليك8_بروسيسور_توكين_هل_نيولين": "flake8.processor.token_is_newline",
    "فليك8_بروسيسور_عدد_بارينثيسيس": "flake8.processor.count_parentheses",
    "فليك8_بروسيسور_ملف_بروسيسور": "flake8.processor.FileProcessor",
    "فليك8_بروسيسور_ملف_بروسيسور_احذف_أول_توكين": "flake8.processor.FileProcessor.delete_first_token",
    "فليك8_بروسيسور_ملف_بروسيسور_اقرأ_أسطر": "flake8.processor.FileProcessor.read_lines",
    "فليك8_بروسيسور_ملف_بروسيسور_اقرأ_أسطر_فروم_ستدين": "flake8.processor.FileProcessor.read_lines_from_stdin",
    "فليك8_بروسيسور_ملف_بروسيسور_اقرأ_أسطر_فروم_فيلينام": "flake8.processor.FileProcessor.read_lines_from_filename",
    "فليك8_بروسيسور_ملف_بروسيسور_التالي_سطر": "flake8.processor.FileProcessor.next_line",
    "فليك8_بروسيسور_ملف_بروسيسور_التالي_لوجيكال_سطر": "flake8.processor.FileProcessor.next_logical_line",
    "فليك8_بروسيسور_ملف_بروسيسور_بويلد_است": "flake8.processor.FileProcessor.build_ast",
    "فليك8_بروسيسور_ملف_بروسيسور_بويلد_لوجيكال_سطر": "flake8.processor.FileProcessor.build_logical_line",
    "فليك8_بروسيسور_ملف_بروسيسور_بويلد_لوجيكال_سطر_توكينس": "flake8.processor.FileProcessor.build_logical_line_tokens",
    "فليك8_بروسيسور_ملف_بروسيسور_تسترينج_بدء": "flake8.processor.FileProcessor.tstring_start",
    "فليك8_بروسيسور_ملف_بروسيسور_جينيرات_توكينس": "flake8.processor.FileProcessor.generate_tokens",
    "فليك8_بروسيسور_ملف_بروسيسور_حدّث_تشيكير_حالة_فور": "flake8.processor.FileProcessor.update_checker_state_for",
    "فليك8_بروسيسور_ملف_بروسيسور_حدّث_حالة": "flake8.processor.FileProcessor.update_state",
    "فليك8_بروسيسور_ملف_بروسيسور_ريسيت_بلانك_قبل": "flake8.processor.FileProcessor.reset_blank_before",
    "فليك8_بروسيسور_ملف_بروسيسور_ستريب_وتف_بوم": "flake8.processor.FileProcessor.strip_utf_bom",
    "فليك8_بروسيسور_ملف_بروسيسور_شاولد_يجنور_ملف": "flake8.processor.FileProcessor.should_ignore_file",
    "فليك8_بروسيسور_ملف_بروسيسور_فسترينج_بدء": "flake8.processor.FileProcessor.fstring_start",
    "فليك8_بروسيسور_ملف_بروسيسور_فيسيتيد_جديد_بلانك_سطر": "flake8.processor.FileProcessor.visited_new_blank_line",
    "فليك8_بروسيسور_ملف_بروسيسور_كيورد_ارجومينتس_فور": "flake8.processor.FileProcessor.keyword_arguments_for",
    "فليك8_بروسيسور_ملف_بروسيسور_ملف_توكينس": "flake8.processor.FileProcessor.file_tokens",
    "فليك8_بروسيسور_ملف_بروسيسور_مولتيلين_نص": "flake8.processor.FileProcessor.multiline_string",
    "فليك8_بروسيسور_ملف_بروسيسور_نوقا_سطر_فور": "flake8.processor.FileProcessor.noqa_line_for",
    "فليك8_بروسيسور_موتات_نص": "flake8.processor.mutate_string",
    "فليك8_بروسيسور_هل_مولتيلين_نص": "flake8.processor.is_multiline_string",
    "فليك8_بروسيسور_هل_يول_توكين": "flake8.processor.is_eol_token",
    "فليك8_بروسيسور_يكسباند_يندينت": "flake8.processor.expand_indent",
    "فليك8_بلوجينس_بيفلاكيس_فلاكيس_تشيكير": "flake8.plugins.pyflakes.FlakesChecker",
    "فليك8_بلوجينس_بيفلاكيس_فلاكيس_تشيكير_أضف_خيارات": "flake8.plugins.pyflakes.FlakesChecker.add_options",
    "فليك8_بلوجينس_بيفلاكيس_فلاكيس_تشيكير_بارس_خيارات": "flake8.plugins.pyflakes.FlakesChecker.parse_options",
    "فليك8_بلوجينس_بيفلاكيس_فلاكيس_تشيكير_شغّل": "flake8.plugins.pyflakes.FlakesChecker.run",
    "فليك8_بلوجينس_بيكوديستيل_بيكوديستيل_فيسيكال": "flake8.plugins.pycodestyle.pycodestyle_physical",
    "فليك8_بلوجينس_بيكوديستيل_بيكوديستيل_لوجيكال": "flake8.plugins.pycodestyle.pycodestyle_logical",
    "فليك8_بلوجينس_ريبورتير_ماك": "flake8.plugins.reporter.make",
    "فليك8_بلوجينس_فيندير_بارس_بلوجين_خيارات": "flake8.plugins.finder.parse_plugin_options",
    "فليك8_بلوجينس_فيندير_بلوجين": "flake8.plugins.finder.Plugin",
    "فليك8_بلوجينس_فيندير_بلوجين_خيارات": "flake8.plugins.finder.PluginOptions",
    "فليك8_بلوجينس_فيندير_بلوجين_خيارات_بلانك": "flake8.plugins.finder.PluginOptions.blank",
    "فليك8_بلوجينس_فيندير_بلوجينس": "flake8.plugins.finder.Plugins",
    "فليك8_بلوجينس_فيندير_بلوجينس_فيرسيونس_نص": "flake8.plugins.finder.Plugins.versions_str",
    "فليك8_بلوجينس_فيندير_بلوجينس_كل_بلوجينس": "flake8.plugins.finder.Plugins.all_plugins",
    "فليك8_بلوجينس_فيندير_تشيكيرس": "flake8.plugins.finder.Checkers",
    "فليك8_بلوجينس_فيندير_جد_بلوجينس": "flake8.plugins.finder.find_plugins",
    "فليك8_بلوجينس_فيندير_حمّل_بلوجينس": "flake8.plugins.finder.load_plugins",
    "فليك8_بلوجينس_فيندير_لوديد_بلوجين": "flake8.plugins.finder.LoadedPlugin",
    "فليك8_تشيكير_جد_وفسيت": "flake8.checker.find_offset",
    "فليك8_تشيكير_ماناجير": "flake8.checker.Manager",
    "فليك8_تشيكير_ماناجير_إيقاف": "flake8.checker.Manager.stop",
    "فليك8_تشيكير_ماناجير_بدء": "flake8.checker.Manager.start",
    "فليك8_تشيكير_ماناجير_ريبورت": "flake8.checker.Manager.report",
    "فليك8_تشيكير_ماناجير_شغّل": "flake8.checker.Manager.run",
    "فليك8_تشيكير_ماناجير_شغّل_باراليل": "flake8.checker.Manager.run_parallel",
    "فليك8_تشيكير_ماناجير_شغّل_سيريال": "flake8.checker.Manager.run_serial",
    "فليك8_تشيكير_ملف_تشيكير": "flake8.checker.FileChecker",
    "فليك8_تشيكير_ملف_تشيكير_بروسيس_توكينس": "flake8.checker.FileChecker.process_tokens",
    "فليك8_تشيكير_ملف_تشيكير_تشيك_فيسيكال_يول": "flake8.checker.FileChecker.check_physical_eol",
    "فليك8_تشيكير_ملف_تشيكير_ريبورت": "flake8.checker.FileChecker.report",
    "فليك8_تشيكير_ملف_تشيكير_شغّل_است_تشيكس": "flake8.checker.FileChecker.run_ast_checks",
    "فليك8_تشيكير_ملف_تشيكير_شغّل_تشيك": "flake8.checker.FileChecker.run_check",
    "فليك8_تشيكير_ملف_تشيكير_شغّل_تشيكس": "flake8.checker.FileChecker.run_checks",
    "فليك8_تشيكير_ملف_تشيكير_شغّل_فيسيكال_تشيكس": "flake8.checker.FileChecker.run_physical_checks",
    "فليك8_تشيكير_ملف_تشيكير_شغّل_لوجيكال_تشيكس": "flake8.checker.FileChecker.run_logical_checks",
    "فليك8_تشيكير_ملف_تشيكير_هاندل_نيولين": "flake8.checker.FileChecker.handle_newline",
    "فليك8_خيارات_إعداد_بارس_إعداد": "flake8.options.config.parse_config",
    "فليك8_خيارات_إعداد_حمّل_إعداد": "flake8.options.config.load_config",
    "فليك8_خيارات_اجريجاتور_اجريجات_خيارات": "flake8.options.aggregator.aggregate_options",
    "فليك8_خيارات_بارس_ارجس_بارس_ارجس": "flake8.options.parse_args.parse_args",
    "فليك8_خيارات_ماناجير_خيار": "flake8.options.manager.Option",
    "فليك8_خيارات_ماناجير_خيار_إلى_ارجبارس": "flake8.options.manager.Option.to_argparse",
    "فليك8_خيارات_ماناجير_خيار_ماناجير": "flake8.options.manager.OptionManager",
    "فليك8_خيارات_ماناجير_خيار_ماناجير_أضف_خيار": "flake8.options.manager.OptionManager.add_option",
    "فليك8_خيارات_ماناجير_خيار_ماناجير_بارس_ارجس": "flake8.options.manager.OptionManager.parse_args",
    "فليك8_خيارات_ماناجير_خيار_ماناجير_ريجيستير_بلوجينس": "flake8.options.manager.OptionManager.register_plugins",
    "فليك8_خيارات_ماناجير_خيار_ماناجير_مدّد_افتراضي_سيليكت": "flake8.options.manager.OptionManager.extend_default_select",
    "فليك8_خيارات_ماناجير_خيار_ماناجير_مدّد_افتراضي_يجنور": "flake8.options.manager.OptionManager.extend_default_ignore",
    "فليك8_خيارات_ماناجير_خيار_نورماليز": "flake8.options.manager.Option.normalize",
    "فليك8_ديسكوفير_فيليس_يكسباند_باثس": "flake8.discover_files.expand_paths",
    "فليك8_ستيل_جويد_ديسيسيون": "flake8.style_guide.Decision",
    "فليك8_ستيل_جويد_ديسيسيون_ينجين": "flake8.style_guide.DecisionEngine",
    "فليك8_ستيل_جويد_ديسيسيون_ينجين_ديسيسيون_فور": "flake8.style_guide.DecisionEngine.decision_for",
    "فليك8_ستيل_جويد_ديسيسيون_ينجين_ماك_ديسيسيون": "flake8.style_guide.DecisionEngine.make_decision",
    "فليك8_ستيل_جويد_ديسيسيون_ينجين_واس_سيليكتيد": "flake8.style_guide.DecisionEngine.was_selected",
    "فليك8_ستيل_جويد_ديسيسيون_ينجين_واس_يجنوريد": "flake8.style_guide.DecisionEngine.was_ignored",
    "فليك8_ستيل_جويد_ستيل_جويد": "flake8.style_guide.StyleGuide",
    "فليك8_ستيل_جويد_ستيل_جويد_ابليس_إلى": "flake8.style_guide.StyleGuide.applies_to",
    "فليك8_ستيل_جويد_ستيل_جويد_انسخ": "flake8.style_guide.StyleGuide.copy",
    "فليك8_ستيل_جويد_ستيل_جويد_بروسيسينج_ملف": "flake8.style_guide.StyleGuide.processing_file",
    "فليك8_ستيل_جويد_ستيل_جويد_شاولد_ريبورت_خطأ": "flake8.style_guide.StyleGuide.should_report_error",
    "فليك8_ستيل_جويد_ستيل_جويد_ماناجير": "flake8.style_guide.StyleGuideManager",
    "فليك8_ستيل_جويد_ستيل_جويد_ماناجير_بروسيسينج_ملف": "flake8.style_guide.StyleGuideManager.processing_file",
    "فليك8_ستيل_جويد_ستيل_جويد_ماناجير_بوبولات_ستيل_جويديس_ويث": "flake8.style_guide.StyleGuideManager.populate_style_guides_with",
    "فليك8_ستيل_جويد_ستيل_جويد_ماناجير_هاندل_خطأ": "flake8.style_guide.StyleGuideManager.handle_error",
    "فليك8_ستيل_جويد_ستيل_جويد_هاندل_خطأ": "flake8.style_guide.StyleGuide.handle_error",
    "فليك8_ستيل_جويد_سيليكتيد": "flake8.style_guide.Selected",
    "فليك8_ستيل_جويد_يجنوريد": "flake8.style_guide.Ignored",
    "فليك8_فورماتينج_أساس_أساس_فورماتير": "flake8.formatting.base.BaseFormatter",
    "فليك8_فورماتينج_أساس_أساس_فورماتير_إيقاف": "flake8.formatting.base.BaseFormatter.stop",
    "فليك8_فورماتينج_أساس_أساس_فورماتير_اكتب": "flake8.formatting.base.BaseFormatter.write",
    "فليك8_فورماتينج_أساس_أساس_فورماتير_بدء": "flake8.formatting.base.BaseFormatter.start",
    "فليك8_فورماتينج_أساس_أساس_فورماتير_بعد_ينيت": "flake8.formatting.base.BaseFormatter.after_init",
    "فليك8_فورماتينج_أساس_أساس_فورماتير_بيجينينج": "flake8.formatting.base.BaseFormatter.beginning",
    "فليك8_فورماتينج_أساس_أساس_فورماتير_شو_إحصاءات": "flake8.formatting.base.BaseFormatter.show_statistics",
    "فليك8_فورماتينج_أساس_أساس_فورماتير_شو_بينتشماركس": "flake8.formatting.base.BaseFormatter.show_benchmarks",
    "فليك8_فورماتينج_أساس_أساس_فورماتير_شو_ساورك": "flake8.formatting.base.BaseFormatter.show_source",
    "فليك8_فورماتينج_أساس_أساس_فورماتير_فورمات": "flake8.formatting.base.BaseFormatter.format",
    "فليك8_فورماتينج_أساس_أساس_فورماتير_فينيشيد": "flake8.formatting.base.BaseFormatter.finished",
    "فليك8_فورماتينج_أساس_أساس_فورماتير_هاندل": "flake8.formatting.base.BaseFormatter.handle",
    "فليك8_فورماتينج_افتراضي_افتراضي": "flake8.formatting.default.Default",
    "فليك8_فورماتينج_افتراضي_افتراضي_بعد_ينيت": "flake8.formatting.default.Default.after_init",
    "فليك8_فورماتينج_افتراضي_بيلينت": "flake8.formatting.default.Pylint",
    "فليك8_فورماتينج_افتراضي_سيمبل_فورماتير": "flake8.formatting.default.SimpleFormatter",
    "فليك8_فورماتينج_افتراضي_سيمبل_فورماتير_فورمات": "flake8.formatting.default.SimpleFormatter.format",
    "فليك8_فورماتينج_افتراضي_فيلينام_فقط": "flake8.formatting.default.FilenameOnly",
    "فليك8_فورماتينج_افتراضي_فيلينام_فقط_بعد_ينيت": "flake8.formatting.default.FilenameOnly.after_init",
    "فليك8_فورماتينج_افتراضي_فيلينام_فقط_شو_ساورك": "flake8.formatting.default.FilenameOnly.show_source",
    "فليك8_فورماتينج_افتراضي_فيلينام_فقط_فورمات": "flake8.formatting.default.FilenameOnly.format",
    "فليك8_فورماتينج_افتراضي_نوثينج": "flake8.formatting.default.Nothing",
    "فليك8_فورماتينج_افتراضي_نوثينج_شو_ساورك": "flake8.formatting.default.Nothing.show_source",
    "فليك8_فورماتينج_افتراضي_نوثينج_فورمات": "flake8.formatting.default.Nothing.format",
    "فليك8_فيولاتيون_فيولاتيون": "flake8.violation.Violation",
    "فليك8_فيولاتيون_فيولاتيون_هل_ينلين_يجنوريد": "flake8.violation.Violation.is_inline_ignored",
    "فليك8_كونفيجور_تسجيل": "flake8.configure_logging",
    "فليك8_مين_ابليكاتيون_ابليكاتيون": "flake8.main.application.Application",
    "فليك8_مين_ابليكاتيون_ابليكاتيون_ريبورت": "flake8.main.application.Application.report",
    "فليك8_مين_ابليكاتيون_ابليكاتيون_ريبورت_إحصاءات": "flake8.main.application.Application.report_statistics",
    "فليك8_مين_ابليكاتيون_ابليكاتيون_ريبورت_بينتشماركس": "flake8.main.application.Application.report_benchmarks",
    "فليك8_مين_ابليكاتيون_ابليكاتيون_ريبورت_يرورس": "flake8.main.application.Application.report_errors",
    "فليك8_مين_ابليكاتيون_ابليكاتيون_شغّل": "flake8.main.application.Application.run",
    "فليك8_مين_ابليكاتيون_ابليكاتيون_شغّل_تشيكس": "flake8.main.application.Application.run_checks",
    "فليك8_مين_ابليكاتيون_ابليكاتيون_ماك_جويد": "flake8.main.application.Application.make_guide",
    "فليك8_مين_ابليكاتيون_ابليكاتيون_ماك_فورماتير": "flake8.main.application.Application.make_formatter",
    "فليك8_مين_ابليكاتيون_ابليكاتيون_ماك_ملف_تشيكير_ماناجير": "flake8.main.application.Application.make_file_checker_manager",
    "فليك8_مين_ابليكاتيون_ابليكاتيون_يكسيت_كود": "flake8.main.application.Application.exit_code",
    "فليك8_مين_ابليكاتيون_ابليكاتيون_ينيتياليز": "flake8.main.application.Application.initialize",
    "فليك8_مين_خيارات_جوبس_ارجومينت": "flake8.main.options.JobsArgument",
    "فليك8_مين_خيارات_ريجيستير_افتراضي_خيارات": "flake8.main.options.register_default_options",
    "فليك8_مين_خيارات_ستاج_1_ارج_بارسير": "flake8.main.options.stage1_arg_parser",
    "فليك8_مين_ديبوج_ينفورماتيون": "flake8.main.debug.information",
    "فليك8_مين_كلي_مين": "flake8.main.cli.main",
    "فليك8_وتيلس_بارس_فاصلة_سيباراتيد_قائمة": "flake8.utils.parse_comma_separated_list",
    "فليك8_وتيلس_بارس_فيليس_إلى_كوديس_مابينج": "flake8.utils.parse_files_to_codes_mapping",
    "فليك8_وتيلس_جلب_بيثون_فيرسيون": "flake8.utils.get_python_version",
    "فليك8_وتيلس_ستدين_جلب_أسطر": "flake8.utils.stdin_get_lines",
    "فليك8_وتيلس_فنماتش": "flake8.utils.fnmatch",
    "فليك8_وتيلس_مطابقات_فيلينام": "flake8.utils.matches_filename",
    "فليك8_وتيلس_نورماليز_باثس": "flake8.utils.normalize_paths",
    "فليك8_وتيلس_نورماليز_بيبي_اسم": "flake8.utils.normalize_pypi_name",
    "فليك8_وتيلس_نورماليز_مسار": "flake8.utils.normalize_path",
    "فليك8_وتيلس_هل_وسينج_ستدين": "flake8.utils.is_using_stdin",
    "فليك8_يكسيبتيونس_بلوجين_ريكويستيد_ونكنون_باراميتيرس": "flake8.exceptions.PluginRequestedUnknownParameters",
    "فليك8_يكسيبتيونس_بلوجين_يكسيكوتيون_فيليد": "flake8.exceptions.PluginExecutionFailed",
    "فليك8_يكسيبتيونس_فلاك_8_استثناء": "flake8.exceptions.Flake8Exception",
    "فليك8_يكسيبتيونس_فيليد_إلى_حمّل_بلوجين": "flake8.exceptions.FailedToLoadPlugin",
    "فليك8_يكسيبتيونس_يرلي_كويت": "flake8.exceptions.EarlyQuit",
    "فليك8_يكسيبتيونس_يكسيكوتيون_خطأ": "flake8.exceptions.ExecutionError",
}

FLAKE8_CONSTS = {
    "فليك8_LOG_فورمات": "flake8.LOG_FORMAT",
    "فليك8_بروسيسور_تسترينج_END": "flake8.processor.TSTRING_END",
    "فليك8_بروسيسور_تسترينج_ميدل": "flake8.processor.TSTRING_MIDDLE",
    "فليك8_بروسيسور_فسترينج_END": "flake8.processor.FSTRING_END",
    "فليك8_بروسيسور_فسترينج_ميدل": "flake8.processor.FSTRING_MIDDLE",
    "فليك8_تشيكير_تسترينج_START": "flake8.checker.TSTRING_START",
    "فليك8_تشيكير_فسترينج_START": "flake8.checker.FSTRING_START",
    "فليك8_ديفاولتس_MAX_LINE_طول": "flake8.defaults.MAX_LINE_LENGTH",
    "فليك8_ديفاولتس_يندينت_SIZE": "flake8.defaults.INDENT_SIZE",
    "فليك8_يكسيبتيونس_بلوجين_ريكويستيد_ونكنون_باراميتيرس_فورمات": "flake8.exceptions.PluginRequestedUnknownParameters.FORMAT",
    "فليك8_يكسيبتيونس_بلوجين_يكسيكوتيون_فيليد_فورمات": "flake8.exceptions.PluginExecutionFailed.FORMAT",
    "فليك8_يكسيبتيونس_فيليد_إلى_حمّل_بلوجين_فورمات": "flake8.exceptions.FailedToLoadPlugin.FORMAT",
}

IMPORT_MODULES = ['flake8', 'flake8.api.legacy', 'flake8.checker', 'flake8.defaults', 'flake8.discover_files', 'flake8.exceptions', 'flake8.formatting.base', 'flake8.formatting.default', 'flake8.main.application', 'flake8.main.cli', 'flake8.main.debug', 'flake8.main.options', 'flake8.options.aggregator', 'flake8.options.config', 'flake8.options.manager', 'flake8.options.parse_args', 'flake8.plugins.finder', 'flake8.plugins.pycodestyle', 'flake8.plugins.pyflakes', 'flake8.plugins.reporter', 'flake8.processor', 'flake8.statistics', 'flake8.style_guide', 'flake8.utils', 'flake8.violation']
IMPORT_CHECK = r"(?<![\w.])(?:flake8)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_HELP = [
    "# flake8 - فحص الكود",
]

_FLAKE8_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_CONSTS:
        return FLAKE8_CONSTS[word]
    if word in FLAKE8_FUNCS:
        return FLAKE8_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_TOKEN.sub(_flake8_replace, text)
