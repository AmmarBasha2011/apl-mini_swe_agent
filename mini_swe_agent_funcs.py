"""مولّد تلقائياً — مكتبة mini_swe_agent لـ APL.

مكتبة minisweagent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية minisweagent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINI_SWE_AGENT_FUNCS = {
    "مينيسويجينت_إعداد_جلب_إعداد_فروم_سبيك": "minisweagent.config.get_config_from_spec",
    "مينيسويجينت_إعداد_جلب_إعداد_مسار": "minisweagent.config.get_config_path",
    "مينيسويجينت_اجينت": "minisweagent.Agent",
    "مينيسويجينت_اجينت_ساف": "minisweagent.Agent.save",
    "مينيسويجينت_اجينت_شغّل": "minisweagent.Agent.run",
    "مينيسويجينت_اجينتس_افتراضي_اجينت_إعداد": "minisweagent.agents.default.AgentConfig",
    "مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت": "minisweagent.agents.default.DefaultAgent",
    "مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_أضف_ميساجيس": "minisweagent.agents.default.DefaultAgent.add_messages",
    "مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_جلب_تيمبلات_فارس": "minisweagent.agents.default.DefaultAgent.get_template_vars",
    "مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_ساف": "minisweagent.agents.default.DefaultAgent.save",
    "مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_ستيب": "minisweagent.agents.default.DefaultAgent.step",
    "مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_سيرياليز": "minisweagent.agents.default.DefaultAgent.serialize",
    "مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_شغّل": "minisweagent.agents.default.DefaultAgent.run",
    "مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_كويري": "minisweagent.agents.default.DefaultAgent.query",
    "مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_هاندل_ونكاوغت_استثناء": "minisweagent.agents.default.DefaultAgent.handle_uncaught_exception",
    "مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_يكسيكوت_اكتيونس": "minisweagent.agents.default.DefaultAgent.execute_actions",
    "مينيسويجينت_اجينتس_جلب_اجينت": "minisweagent.agents.get_agent",
    "مينيسويجينت_اجينتس_جلب_اجينت_كلاس": "minisweagent.agents.get_agent_class",
    "مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت": "minisweagent.agents.interactive.InteractiveAgent",
    "مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت_أضف_ميساجيس": "minisweagent.agents.interactive.InteractiveAgent.add_messages",
    "مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت_إعداد": "minisweagent.agents.interactive.InteractiveAgentConfig",
    "مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت_ستيب": "minisweagent.agents.interactive.InteractiveAgent.step",
    "مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت_كويري": "minisweagent.agents.interactive.InteractiveAgent.query",
    "مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت_يكسيكوت_اكتيونس": "minisweagent.agents.interactive.InteractiveAgent.execute_actions",
    "مينيسويجينت_شغّل_بينتشماركس_بروجرامبينتش_انسخ_سوبميسيون": "minisweagent.run.benchmarks.programbench.copy_submission",
    "مينيسويجينت_شغّل_بينتشماركس_بروجرامبينتش_بروجرام_بينتش_اجينت": "minisweagent.run.benchmarks.programbench.ProgramBenchAgent",
    "مينيسويجينت_شغّل_بينتشماركس_بروجرامبينتش_بروجرام_بينتش_اجينت_سيرياليز": "minisweagent.run.benchmarks.programbench.ProgramBenchAgent.serialize",
    "مينيسويجينت_شغّل_بينتشماركس_بروجرامبينتش_بروسيس_ينستانك": "minisweagent.run.benchmarks.programbench.process_instance",
    "مينيسويجينت_شغّل_بينتشماركس_بروجرامبينتش_مين": "minisweagent.run.benchmarks.programbench.main",
    "مينيسويجينت_شغّل_بينتشماركس_سويبينتش_احذف_فروم_بريدس_ملف": "minisweagent.run.benchmarks.swebench.remove_from_preds_file",
    "مينيسويجينت_شغّل_بينتشماركس_سويبينتش_بروسيس_ينستانك": "minisweagent.run.benchmarks.swebench.process_instance",
    "مينيسويجينت_شغّل_بينتشماركس_سويبينتش_جلب_سب_ينفيرونمينت": "minisweagent.run.benchmarks.swebench.get_sb_environment",
    "مينيسويجينت_شغّل_بينتشماركس_سويبينتش_جلب_سويبينتش_دوكير_يماج_اسم": "minisweagent.run.benchmarks.swebench.get_swebench_docker_image_name",
    "مينيسويجينت_شغّل_بينتشماركس_سويبينتش_حدّث_بريدس_ملف": "minisweagent.run.benchmarks.swebench.update_preds_file",
    "مينيسويجينت_شغّل_بينتشماركس_سويبينتش_سينجل_مين": "minisweagent.run.benchmarks.swebench_single.main",
    "مينيسويجينت_شغّل_بينتشماركس_سويبينتش_صفّي_ينستانسيس": "minisweagent.run.benchmarks.swebench.filter_instances",
    "مينيسويجينت_شغّل_بينتشماركس_سويبينتش_مين": "minisweagent.run.benchmarks.swebench.main",
    "مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير": "minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager",
    "مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_برينت_ريبورت": "minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.print_report",
    "مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_حدّث_يكسيت_ستاتوس_تابل": "minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.update_exit_status_table",
    "مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_حدّث_ينستانك_ستاتوس": "minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.update_instance_status",
    "مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_عند_ونكاوغت_استثناء": "minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.on_uncaught_exception",
    "مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_عند_ينستانك_بدء": "minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.on_instance_start",
    "مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_عند_ينستانك_نهاية": "minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.on_instance_end",
    "مينيسويجينت_شغّل_بينتشماركس_وتيلس_كومون_بروجريس_تراكينج_اجينت": "minisweagent.run.benchmarks.utils.common.ProgressTrackingAgent",
    "مينيسويجينت_شغّل_بينتشماركس_وتيلس_كومون_بروجريس_تراكينج_اجينت_ستيب": "minisweagent.run.benchmarks.utils.common.ProgressTrackingAgent.step",
    "مينيسويجينت_شغّل_ميني_مين": "minisweagent.run.mini.main",
    "مينيسويجينت_شغّل_هيلو_ورلد_مين": "minisweagent.run.hello_world.main",
    "مينيسويجينت_شغّل_وتيليتيس_إعداد_برومبت": "minisweagent.run.utilities.config.prompt",
    "مينيسويجينت_شغّل_وتيليتيس_إعداد_سيتوب": "minisweagent.run.utilities.config.setup",
    "مينيسويجينت_شغّل_وتيليتيس_إعداد_ضبط": "minisweagent.run.utilities.config.set",
    "مينيسويجينت_شغّل_وتيليتيس_إعداد_كونفيجور_يف_أول_وقت": "minisweagent.run.utilities.config.configure_if_first_time",
    "مينيسويجينت_شغّل_وتيليتيس_إعداد_ونسيت": "minisweagent.run.utilities.config.unset",
    "مينيسويجينت_شغّل_وتيليتيس_إعداد_يديت": "minisweagent.run.utilities.config.edit",
    "مينيسويجينت_شغّل_وتيليتيس_ميني_يكسترا_جلب_دوكسترينج": "minisweagent.run.utilities.mini_extra.get_docstring",
    "مينيسويجينت_شغّل_وتيليتيس_ميني_يكسترا_مين": "minisweagent.run.utilities.mini_extra.main",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_بيندينج_كوماند_بروفيدير": "minisweagent.run.utilities.inspector.BindingCommandProvider",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_بيندينج_كوماند_بروفيدير_ديسكوفير": "minisweagent.run.utilities.inspector.BindingCommandProvider.discover",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_بيندينج_كوماند_بروفيدير_سيرتش": "minisweagent.run.utilities.inspector.BindingCommandProvider.search",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور": "minisweagent.run.utilities.inspector.TrajectoryInspector",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_آخر_ستيب": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_last_step",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_أول_ستيب": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_first_step",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_افتح_ين_جليس": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_open_in_jless",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_افتح_ين_جليس_كل": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_open_in_jless_all",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_التالي_تراجيكتوري": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_next_trajectory",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_التالي_ستيب": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_next_step",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_بريفياوس_تراجيكتوري": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_previous_trajectory",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_بريفياوس_ستيب": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_previous_step",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_توجل_ريسونينج": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_toggle_reasoning",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_ريلود": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_reload",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_سكرول_دون": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_scroll_down",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_سكرول_وب": "minisweagent.run.utilities.inspector.TrajectoryInspector.action_scroll_up",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_حدّث_كونتينت": "minisweagent.run.utilities.inspector.TrajectoryInspector.update_content",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_عند_ماونت": "minisweagent.run.utilities.inspector.TrajectoryInspector.on_mount",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_كومبوس": "minisweagent.run.utilities.inspector.TrajectoryInspector.compose",
    "مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_مين": "minisweagent.run.utilities.inspector.main",
    "مينيسويجينت_موديل": "minisweagent.Model",
    "مينيسويجينت_موديل_جلب_تيمبلات_فارس": "minisweagent.Model.get_template_vars",
    "مينيسويجينت_موديل_سيرياليز": "minisweagent.Model.serialize",
    "مينيسويجينت_موديل_فورمات_ميساج": "minisweagent.Model.format_message",
    "مينيسويجينت_موديل_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.Model.format_observation_messages",
    "مينيسويجينت_موديل_كويري": "minisweagent.Model.query",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل": "minisweagent.models.test_models.DeterministicToolcallModel",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_إعداد": "minisweagent.models.test_models.DeterministicToolcallModelConfig",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_جلب_تيمبلات_فارس": "minisweagent.models.test_models.DeterministicToolcallModel.get_template_vars",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_سيرياليز": "minisweagent.models.test_models.DeterministicToolcallModel.serialize",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_فورمات_ميساج": "minisweagent.models.test_models.DeterministicToolcallModel.format_message",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.models.test_models.DeterministicToolcallModel.format_observation_messages",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_كويري": "minisweagent.models.test_models.DeterministicToolcallModel.query",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل": "minisweagent.models.test_models.DeterministicResponseAPIToolcallModel",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_إعداد": "minisweagent.models.test_models.DeterministicResponseAPIToolcallModelConfig",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_جلب_تيمبلات_فارس": "minisweagent.models.test_models.DeterministicResponseAPIToolcallModel.get_template_vars",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_سيرياليز": "minisweagent.models.test_models.DeterministicResponseAPIToolcallModel.serialize",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_فورمات_ميساج": "minisweagent.models.test_models.DeterministicResponseAPIToolcallModel.format_message",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.models.test_models.DeterministicResponseAPIToolcallModel.format_observation_messages",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_كويري": "minisweagent.models.test_models.DeterministicResponseAPIToolcallModel.query",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل": "minisweagent.models.test_models.DeterministicModel",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_إعداد": "minisweagent.models.test_models.DeterministicModelConfig",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_جلب_تيمبلات_فارس": "minisweagent.models.test_models.DeterministicModel.get_template_vars",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_سيرياليز": "minisweagent.models.test_models.DeterministicModel.serialize",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_فورمات_ميساج": "minisweagent.models.test_models.DeterministicModel.format_message",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.models.test_models.DeterministicModel.format_observation_messages",
    "مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_كويري": "minisweagent.models.test_models.DeterministicModel.query",
    "مينيسويجينت_موديلس_تيست_موديلس_ماك_اوتبوت": "minisweagent.models.test_models.make_output",
    "مينيسويجينت_موديلس_تيست_موديلس_ماك_تولكال_اوتبوت": "minisweagent.models.test_models.make_toolcall_output",
    "مينيسويجينت_موديلس_تيست_موديلس_ماك_ريسبونس_ابي_اوتبوت": "minisweagent.models.test_models.make_response_api_output",
    "مينيسويجينت_موديلس_جلب_موديل": "minisweagent.models.get_model",
    "مينيسويجينت_موديلس_جلب_موديل_اسم": "minisweagent.models.get_model_name",
    "مينيسويجينت_موديلس_جلب_موديل_كلاس": "minisweagent.models.get_model_class",
    "مينيسويجينت_موديلس_جلوبال_موديل_إحصاءات": "minisweagent.models.GlobalModelStats",
    "مينيسويجينت_موديلس_جلوبال_موديل_إحصاءات_أضف": "minisweagent.models.GlobalModelStats.add",
    "مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_API_خطأ": "minisweagent.models.requesty_model.RequestyAPIError",
    "مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_اوثينتيكاتيون_خطأ": "minisweagent.models.requesty_model.RequestyAuthenticationError",
    "مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_معدل_حد_خطأ": "minisweagent.models.requesty_model.RequestyRateLimitError",
    "مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل": "minisweagent.models.requesty_model.RequestyModel",
    "مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_إعداد": "minisweagent.models.requesty_model.RequestyModelConfig",
    "مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_جلب_تيمبلات_فارس": "minisweagent.models.requesty_model.RequestyModel.get_template_vars",
    "مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_سيرياليز": "minisweagent.models.requesty_model.RequestyModel.serialize",
    "مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_فورمات_ميساج": "minisweagent.models.requesty_model.RequestyModel.format_message",
    "مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.models.requesty_model.RequestyModel.format_observation_messages",
    "مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_كويري": "minisweagent.models.requesty_model.RequestyModel.query",
    "مينيسويجينت_موديلس_ليتيلم_تيكستباسيد_موديل_ليتيلم_تيكستباسيد_موديل": "minisweagent.models.litellm_textbased_model.LitellmTextbasedModel",
    "مينيسويجينت_موديلس_ليتيلم_تيكستباسيد_موديل_ليتيلم_تيكستباسيد_موديل_إعداد": "minisweagent.models.litellm_textbased_model.LitellmTextbasedModelConfig",
    "مينيسويجينت_موديلس_ليتيلم_تيكستباسيد_موديل_ليتيلم_تيكستباسيد_موديل_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.models.litellm_textbased_model.LitellmTextbasedModel.format_observation_messages",
    "مينيسويجينت_موديلس_ليتيلم_ريسبونس_موديل_ليتيلم_ريسبونس_موديل": "minisweagent.models.litellm_response_model.LitellmResponseModel",
    "مينيسويجينت_موديلس_ليتيلم_ريسبونس_موديل_ليتيلم_ريسبونس_موديل_إعداد": "minisweagent.models.litellm_response_model.LitellmResponseModelConfig",
    "مينيسويجينت_موديلس_ليتيلم_ريسبونس_موديل_ليتيلم_ريسبونس_موديل_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.models.litellm_response_model.LitellmResponseModel.format_observation_messages",
    "مينيسويجينت_موديلس_ليتيلم_ريسبونس_موديل_ليتيلم_ريسبونس_موديل_كويري": "minisweagent.models.litellm_response_model.LitellmResponseModel.query",
    "مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل": "minisweagent.models.litellm_model.LitellmModel",
    "مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_إعداد": "minisweagent.models.litellm_model.LitellmModelConfig",
    "مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_جلب_تيمبلات_فارس": "minisweagent.models.litellm_model.LitellmModel.get_template_vars",
    "مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_سيرياليز": "minisweagent.models.litellm_model.LitellmModel.serialize",
    "مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_فورمات_ميساج": "minisweagent.models.litellm_model.LitellmModel.format_message",
    "مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.models.litellm_model.LitellmModel.format_observation_messages",
    "مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_كويري": "minisweagent.models.litellm_model.LitellmModel.query",
    "مينيسويجينت_موديلس_وبينراوتير_تيكستباسيد_موديل_افتح_راوتير_تيكستباسيد_موديل": "minisweagent.models.openrouter_textbased_model.OpenRouterTextbasedModel",
    "مينيسويجينت_موديلس_وبينراوتير_تيكستباسيد_موديل_افتح_راوتير_تيكستباسيد_موديل_إعداد": "minisweagent.models.openrouter_textbased_model.OpenRouterTextbasedModelConfig",
    "مينيسويجينت_موديلس_وبينراوتير_تيكستباسيد_موديل_افتح_راوتير_تيكستباسيد_موديل_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.models.openrouter_textbased_model.OpenRouterTextbasedModel.format_observation_messages",
    "مينيسويجينت_موديلس_وبينراوتير_ريسبونس_موديل_افتح_راوتير_ريسبونس_موديل": "minisweagent.models.openrouter_response_model.OpenRouterResponseModel",
    "مينيسويجينت_موديلس_وبينراوتير_ريسبونس_موديل_افتح_راوتير_ريسبونس_موديل_إعداد": "minisweagent.models.openrouter_response_model.OpenRouterResponseModelConfig",
    "مينيسويجينت_موديلس_وبينراوتير_ريسبونس_موديل_افتح_راوتير_ريسبونس_موديل_فورمات_ميساج": "minisweagent.models.openrouter_response_model.OpenRouterResponseModel.format_message",
    "مينيسويجينت_موديلس_وبينراوتير_ريسبونس_موديل_افتح_راوتير_ريسبونس_موديل_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.models.openrouter_response_model.OpenRouterResponseModel.format_observation_messages",
    "مينيسويجينت_موديلس_وبينراوتير_ريسبونس_موديل_افتح_راوتير_ريسبونس_موديل_كويري": "minisweagent.models.openrouter_response_model.OpenRouterResponseModel.query",
    "مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_API_خطأ": "minisweagent.models.openrouter_model.OpenRouterAPIError",
    "مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_اوثينتيكاتيون_خطأ": "minisweagent.models.openrouter_model.OpenRouterAuthenticationError",
    "مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_معدل_حد_خطأ": "minisweagent.models.openrouter_model.OpenRouterRateLimitError",
    "مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل": "minisweagent.models.openrouter_model.OpenRouterModel",
    "مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_إعداد": "minisweagent.models.openrouter_model.OpenRouterModelConfig",
    "مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_جلب_تيمبلات_فارس": "minisweagent.models.openrouter_model.OpenRouterModel.get_template_vars",
    "مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_سيرياليز": "minisweagent.models.openrouter_model.OpenRouterModel.serialize",
    "مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_فورمات_ميساج": "minisweagent.models.openrouter_model.OpenRouterModel.format_message",
    "مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.models.openrouter_model.OpenRouterModel.format_observation_messages",
    "مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_كويري": "minisweagent.models.openrouter_model.OpenRouterModel.query",
    "مينيسويجينت_موديلس_وتيلس_إعادة_محاولة_إعادة_محاولة": "minisweagent.models.utils.retry.retry",
    "مينيسويجينت_موديلس_وتيلس_اكتيونس_تولكال_بارس_تولكال_اكتيونس": "minisweagent.models.utils.actions_toolcall.parse_toolcall_actions",
    "مينيسويجينت_موديلس_وتيلس_اكتيونس_تولكال_ريسبونس_بارس_تولكال_اكتيونس_ريسبونس": "minisweagent.models.utils.actions_toolcall_response.parse_toolcall_actions_response",
    "مينيسويجينت_موديلس_وتيلس_اكتيونس_تولكال_ريسبونس_فورمات_تولكال_وبسيرفاتيون_ميساجيس": "minisweagent.models.utils.actions_toolcall_response.format_toolcall_observation_messages",
    "مينيسويجينت_موديلس_وتيلس_اكتيونس_تولكال_ريسبونس_فينيش_ريسون_فروم_ريسبونسيس_ابي": "minisweagent.models.utils.actions_toolcall_response.finish_reason_from_responses_api",
    "مينيسويجينت_موديلس_وتيلس_اكتيونس_تولكال_فورمات_تولكال_وبسيرفاتيون_ميساجيس": "minisweagent.models.utils.actions_toolcall.format_toolcall_observation_messages",
    "مينيسويجينت_موديلس_وتيلس_اكتيونس_نص_بارس_ريجيكس_اكتيونس": "minisweagent.models.utils.actions_text.parse_regex_actions",
    "مينيسويجينت_موديلس_وتيلس_اكتيونس_نص_فورمات_وبسيرفاتيون_ميساجيس": "minisweagent.models.utils.actions_text.format_observation_messages",
    "مينيسويجينت_موديلس_وتيلس_ذاكرة_مؤقتة_كونترول_ضبط_ذاكرة_مؤقتة_كونترول": "minisweagent.models.utils.cache_control.set_cache_control",
    "مينيسويجينت_موديلس_وتيلس_كونتينت_نص_جلب_كونتينت_نص": "minisweagent.models.utils.content_string.get_content_string",
    "مينيسويجينت_موديلس_وتيلس_وبيني_مولتيمودال_يكسباند_مولتيمودال_كونتينت": "minisweagent.models.utils.openai_multimodal.expand_multimodal_content",
    "مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل": "minisweagent.models.extra.roulette.RouletteModel",
    "مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل_إعداد": "minisweagent.models.extra.roulette.RouletteModelConfig",
    "مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل_جلب_تيمبلات_فارس": "minisweagent.models.extra.roulette.RouletteModel.get_template_vars",
    "مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل_سيرياليز": "minisweagent.models.extra.roulette.RouletteModel.serialize",
    "مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل_سيليكت_موديل": "minisweagent.models.extra.roulette.RouletteModel.select_model",
    "مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل_كويري": "minisweagent.models.extra.roulette.RouletteModel.query",
    "مينيسويجينت_موديلس_يكسترا_راوليت_ينتيرليفينج_موديل": "minisweagent.models.extra.roulette.InterleavingModel",
    "مينيسويجينت_موديلس_يكسترا_راوليت_ينتيرليفينج_موديل_إعداد": "minisweagent.models.extra.roulette.InterleavingModelConfig",
    "مينيسويجينت_موديلس_يكسترا_راوليت_ينتيرليفينج_موديل_سيليكت_موديل": "minisweagent.models.extra.roulette.InterleavingModel.select_model",
    "مينيسويجينت_وتيلس_سجل_أضف_ملف_هاندلير": "minisweagent.utils.log.add_file_handler",
    "مينيسويجينت_وتيلس_سيرياليز_ريكورسيف_ميرج": "minisweagent.utils.serialize.recursive_merge",
    "مينيسويجينت_يكسيبتيونس_سوبميتيد": "minisweagent.exceptions.Submitted",
    "مينيسويجينت_يكسيبتيونس_فورمات_خطأ": "minisweagent.exceptions.FormatError",
    "مينيسويجينت_يكسيبتيونس_ليميتس_يكسيديد": "minisweagent.exceptions.LimitsExceeded",
    "مينيسويجينت_يكسيبتيونس_وسير_ينتيروبتيون": "minisweagent.exceptions.UserInterruption",
    "مينيسويجينت_يكسيبتيونس_وقت_يكسيديد": "minisweagent.exceptions.TimeExceeded",
    "مينيسويجينت_يكسيبتيونس_ينتيروبت_اجينت_فلو": "minisweagent.exceptions.InterruptAgentFlow",
    "مينيسويجينت_ينفيرونمينت": "minisweagent.Environment",
    "مينيسويجينت_ينفيرونمينت_جلب_تيمبلات_فارس": "minisweagent.Environment.get_template_vars",
    "مينيسويجينت_ينفيرونمينت_سيرياليز": "minisweagent.Environment.serialize",
    "مينيسويجينت_ينفيرونمينت_يكسيكوت": "minisweagent.Environment.execute",
    "مينيسويجينت_ينفيرونمينتس_جلب_ينفيرونمينت": "minisweagent.environments.get_environment",
    "مينيسويجينت_ينفيرونمينتس_جلب_ينفيرونمينت_كلاس": "minisweagent.environments.get_environment_class",
    "مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت": "minisweagent.environments.docker.DockerEnvironment",
    "مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت_إعداد": "minisweagent.environments.docker.DockerEnvironmentConfig",
    "مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت_جلب_تيمبلات_فارس": "minisweagent.environments.docker.DockerEnvironment.get_template_vars",
    "مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت_سيرياليز": "minisweagent.environments.docker.DockerEnvironment.serialize",
    "مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت_كلينوب": "minisweagent.environments.docker.DockerEnvironment.cleanup",
    "مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت_يكسيكوت": "minisweagent.environments.docker.DockerEnvironment.execute",
    "مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت": "minisweagent.environments.singularity.SingularityEnvironment",
    "مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت_إعداد": "minisweagent.environments.singularity.SingularityEnvironmentConfig",
    "مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت_جلب_تيمبلات_فارس": "minisweagent.environments.singularity.SingularityEnvironment.get_template_vars",
    "مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت_سيرياليز": "minisweagent.environments.singularity.SingularityEnvironment.serialize",
    "مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت_كلينوب": "minisweagent.environments.singularity.SingularityEnvironment.cleanup",
    "مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت_يكسيكوت": "minisweagent.environments.singularity.SingularityEnvironment.execute",
    "مينيسويجينت_ينفيرونمينتس_لوكال_لوكال_ينفيرونمينت": "minisweagent.environments.local.LocalEnvironment",
    "مينيسويجينت_ينفيرونمينتس_لوكال_لوكال_ينفيرونمينت_إعداد": "minisweagent.environments.local.LocalEnvironmentConfig",
    "مينيسويجينت_ينفيرونمينتس_لوكال_لوكال_ينفيرونمينت_جلب_تيمبلات_فارس": "minisweagent.environments.local.LocalEnvironment.get_template_vars",
    "مينيسويجينت_ينفيرونمينتس_لوكال_لوكال_ينفيرونمينت_سيرياليز": "minisweagent.environments.local.LocalEnvironment.serialize",
    "مينيسويجينت_ينفيرونمينتس_لوكال_لوكال_ينفيرونمينت_يكسيكوت": "minisweagent.environments.local.LocalEnvironment.execute",
    "مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت": "minisweagent.environments.extra.bubblewrap.BubblewrapEnvironment",
    "مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت_إعداد": "minisweagent.environments.extra.bubblewrap.BubblewrapEnvironmentConfig",
    "مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت_جلب_تيمبلات_فارس": "minisweagent.environments.extra.bubblewrap.BubblewrapEnvironment.get_template_vars",
    "مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت_سيرياليز": "minisweagent.environments.extra.bubblewrap.BubblewrapEnvironment.serialize",
    "مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت_كلينوب": "minisweagent.environments.extra.bubblewrap.BubblewrapEnvironment.cleanup",
    "مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت_يكسيكوت": "minisweagent.environments.extra.bubblewrap.BubblewrapEnvironment.execute",
}

MINI_SWE_AGENT_CONSTS = {
    "مينيسويجينت_موديلس_وتيلس_وبيني_مولتيمودال_افتراضي_مولتيمودال_REGEX": "minisweagent.models.utils.openai_multimodal.DEFAULT_MULTIMODAL_REGEX",
}

IMPORT_MODULES = ['minisweagent', 'minisweagent.agents', 'minisweagent.agents.default', 'minisweagent.agents.interactive', 'minisweagent.config', 'minisweagent.environments', 'minisweagent.environments.docker', 'minisweagent.environments.extra.bubblewrap', 'minisweagent.environments.local', 'minisweagent.environments.singularity', 'minisweagent.exceptions', 'minisweagent.models', 'minisweagent.models.extra.roulette', 'minisweagent.models.litellm_model', 'minisweagent.models.litellm_response_model', 'minisweagent.models.litellm_textbased_model', 'minisweagent.models.openrouter_model', 'minisweagent.models.openrouter_response_model', 'minisweagent.models.openrouter_textbased_model', 'minisweagent.models.requesty_model', 'minisweagent.models.test_models', 'minisweagent.models.utils.actions_text', 'minisweagent.models.utils.actions_toolcall', 'minisweagent.models.utils.actions_toolcall_response', 'minisweagent.models.utils.cache_control', 'minisweagent.models.utils.content_string', 'minisweagent.models.utils.openai_multimodal', 'minisweagent.models.utils.retry', 'minisweagent.run.benchmarks.programbench', 'minisweagent.run.benchmarks.swebench', 'minisweagent.run.benchmarks.swebench_single', 'minisweagent.run.benchmarks.utils.batch_progress', 'minisweagent.run.benchmarks.utils.common', 'minisweagent.run.hello_world', 'minisweagent.run.mini', 'minisweagent.run.utilities.config', 'minisweagent.run.utilities.inspector', 'minisweagent.run.utilities.mini_extra', 'minisweagent.utils.log', 'minisweagent.utils.serialize']
IMPORT_CHECK = r"(?<![\w.])(?:minisweagent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINI_SWE_AGENT_HELP = [
    "# mini_swe_agent - مكتبة minisweagent للغة APL",
]

_MINI_SWE_AGENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mini_swe_agent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINI_SWE_AGENT_CONSTS:
        return MINI_SWE_AGENT_CONSTS[word]
    if word in MINI_SWE_AGENT_FUNCS:
        return MINI_SWE_AGENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINI_SWE_AGENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINI_SWE_AGENT_TOKEN.sub(_mini_swe_agent_replace, text)
