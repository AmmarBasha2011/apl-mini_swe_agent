Last updated: 2026-12-10

# مكتبة mini_swe_agent للغة APL

مكتبة minisweagent للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `minisweagent`.

## التثبيت

```
عمار مكتبة تحميل mini_swe_agent
```

أو من داخل مشروعك:

```apl
استورد minisweagent
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `minisweagent`، فلازم تكون متسطبة:

```
pip install mini-swe-agent
```

## الكلمات اللي بتضيفها

**211 عنصراً عربياً** (الدوال: 210، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مينيسويجينت_إعداد_جلب_إعداد_فروم_سبيك` | `minisweagent.config.get_config_from_spec` | دالة |
| `مينيسويجينت_إعداد_جلب_إعداد_مسار` | `minisweagent.config.get_config_path` | دالة |
| `مينيسويجينت_اجينت` | `minisweagent.Agent` | دالة |
| `مينيسويجينت_اجينت_ساف` | `minisweagent.Agent.save` | دالة |
| `مينيسويجينت_اجينت_شغّل` | `minisweagent.Agent.run` | دالة |
| `مينيسويجينت_اجينتس_افتراضي_اجينت_إعداد` | `minisweagent.agents.default.AgentConfig` | دالة |
| `مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت` | `minisweagent.agents.default.DefaultAgent` | دالة |
| `مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_أضف_ميساجيس` | `minisweagent.agents.default.DefaultAgent.add_messages` | دالة |
| `مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_جلب_تيمبلات_فارس` | `minisweagent.agents.default.DefaultAgent.get_template_vars` | دالة |
| `مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_ساف` | `minisweagent.agents.default.DefaultAgent.save` | دالة |
| `مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_ستيب` | `minisweagent.agents.default.DefaultAgent.step` | دالة |
| `مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_سيرياليز` | `minisweagent.agents.default.DefaultAgent.serialize` | دالة |
| `مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_شغّل` | `minisweagent.agents.default.DefaultAgent.run` | دالة |
| `مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_كويري` | `minisweagent.agents.default.DefaultAgent.query` | دالة |
| `مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_هاندل_ونكاوغت_استثناء` | `minisweagent.agents.default.DefaultAgent.handle_uncaught_exception` | دالة |
| `مينيسويجينت_اجينتس_افتراضي_افتراضي_اجينت_يكسيكوت_اكتيونس` | `minisweagent.agents.default.DefaultAgent.execute_actions` | دالة |
| `مينيسويجينت_اجينتس_جلب_اجينت` | `minisweagent.agents.get_agent` | دالة |
| `مينيسويجينت_اجينتس_جلب_اجينت_كلاس` | `minisweagent.agents.get_agent_class` | دالة |
| `مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت` | `minisweagent.agents.interactive.InteractiveAgent` | دالة |
| `مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت_أضف_ميساجيس` | `minisweagent.agents.interactive.InteractiveAgent.add_messages` | دالة |
| `مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت_إعداد` | `minisweagent.agents.interactive.InteractiveAgentConfig` | دالة |
| `مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت_ستيب` | `minisweagent.agents.interactive.InteractiveAgent.step` | دالة |
| `مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت_كويري` | `minisweagent.agents.interactive.InteractiveAgent.query` | دالة |
| `مينيسويجينت_اجينتس_ينتيراكتيف_ينتيراكتيف_اجينت_يكسيكوت_اكتيونس` | `minisweagent.agents.interactive.InteractiveAgent.execute_actions` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_بروجرامبينتش_انسخ_سوبميسيون` | `minisweagent.run.benchmarks.programbench.copy_submission` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_بروجرامبينتش_بروجرام_بينتش_اجينت` | `minisweagent.run.benchmarks.programbench.ProgramBenchAgent` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_بروجرامبينتش_بروجرام_بينتش_اجينت_سيرياليز` | `minisweagent.run.benchmarks.programbench.ProgramBenchAgent.serialize` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_بروجرامبينتش_بروسيس_ينستانك` | `minisweagent.run.benchmarks.programbench.process_instance` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_بروجرامبينتش_مين` | `minisweagent.run.benchmarks.programbench.main` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_سويبينتش_احذف_فروم_بريدس_ملف` | `minisweagent.run.benchmarks.swebench.remove_from_preds_file` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_سويبينتش_بروسيس_ينستانك` | `minisweagent.run.benchmarks.swebench.process_instance` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_سويبينتش_جلب_سب_ينفيرونمينت` | `minisweagent.run.benchmarks.swebench.get_sb_environment` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_سويبينتش_جلب_سويبينتش_دوكير_يماج_اسم` | `minisweagent.run.benchmarks.swebench.get_swebench_docker_image_name` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_سويبينتش_حدّث_بريدس_ملف` | `minisweagent.run.benchmarks.swebench.update_preds_file` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_سويبينتش_سينجل_مين` | `minisweagent.run.benchmarks.swebench_single.main` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_سويبينتش_صفّي_ينستانسيس` | `minisweagent.run.benchmarks.swebench.filter_instances` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_سويبينتش_مين` | `minisweagent.run.benchmarks.swebench.main` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير` | `minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_برينت_ريبورت` | `minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.print_report` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_حدّث_يكسيت_ستاتوس_تابل` | `minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.update_exit_status_table` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_حدّث_ينستانك_ستاتوس` | `minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.update_instance_status` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_عند_ونكاوغت_استثناء` | `minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.on_uncaught_exception` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_عند_ينستانك_بدء` | `minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.on_instance_start` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_وتيلس_باتش_بروجريس_شغّل_باتش_بروجريس_ماناجير_عند_ينستانك_نهاية` | `minisweagent.run.benchmarks.utils.batch_progress.RunBatchProgressManager.on_instance_end` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_وتيلس_كومون_بروجريس_تراكينج_اجينت` | `minisweagent.run.benchmarks.utils.common.ProgressTrackingAgent` | دالة |
| `مينيسويجينت_شغّل_بينتشماركس_وتيلس_كومون_بروجريس_تراكينج_اجينت_ستيب` | `minisweagent.run.benchmarks.utils.common.ProgressTrackingAgent.step` | دالة |
| `مينيسويجينت_شغّل_ميني_مين` | `minisweagent.run.mini.main` | دالة |
| `مينيسويجينت_شغّل_هيلو_ورلد_مين` | `minisweagent.run.hello_world.main` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_إعداد_برومبت` | `minisweagent.run.utilities.config.prompt` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_إعداد_سيتوب` | `minisweagent.run.utilities.config.setup` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_إعداد_ضبط` | `minisweagent.run.utilities.config.set` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_إعداد_كونفيجور_يف_أول_وقت` | `minisweagent.run.utilities.config.configure_if_first_time` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_إعداد_ونسيت` | `minisweagent.run.utilities.config.unset` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_إعداد_يديت` | `minisweagent.run.utilities.config.edit` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ميني_يكسترا_جلب_دوكسترينج` | `minisweagent.run.utilities.mini_extra.get_docstring` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ميني_يكسترا_مين` | `minisweagent.run.utilities.mini_extra.main` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_بيندينج_كوماند_بروفيدير` | `minisweagent.run.utilities.inspector.BindingCommandProvider` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_بيندينج_كوماند_بروفيدير_ديسكوفير` | `minisweagent.run.utilities.inspector.BindingCommandProvider.discover` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_بيندينج_كوماند_بروفيدير_سيرتش` | `minisweagent.run.utilities.inspector.BindingCommandProvider.search` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور` | `minisweagent.run.utilities.inspector.TrajectoryInspector` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_آخر_ستيب` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_last_step` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_أول_ستيب` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_first_step` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_افتح_ين_جليس` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_open_in_jless` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_افتح_ين_جليس_كل` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_open_in_jless_all` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_التالي_تراجيكتوري` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_next_trajectory` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_التالي_ستيب` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_next_step` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_بريفياوس_تراجيكتوري` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_previous_trajectory` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_بريفياوس_ستيب` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_previous_step` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_توجل_ريسونينج` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_toggle_reasoning` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_ريلود` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_reload` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_سكرول_دون` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_scroll_down` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_اكتيون_سكرول_وب` | `minisweagent.run.utilities.inspector.TrajectoryInspector.action_scroll_up` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_حدّث_كونتينت` | `minisweagent.run.utilities.inspector.TrajectoryInspector.update_content` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_عند_ماونت` | `minisweagent.run.utilities.inspector.TrajectoryInspector.on_mount` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_تراجيكتوري_ينسبيكتور_كومبوس` | `minisweagent.run.utilities.inspector.TrajectoryInspector.compose` | دالة |
| `مينيسويجينت_شغّل_وتيليتيس_ينسبيكتور_مين` | `minisweagent.run.utilities.inspector.main` | دالة |
| `مينيسويجينت_موديل` | `minisweagent.Model` | دالة |
| `مينيسويجينت_موديل_جلب_تيمبلات_فارس` | `minisweagent.Model.get_template_vars` | دالة |
| `مينيسويجينت_موديل_سيرياليز` | `minisweagent.Model.serialize` | دالة |
| `مينيسويجينت_موديل_فورمات_ميساج` | `minisweagent.Model.format_message` | دالة |
| `مينيسويجينت_موديل_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.Model.format_observation_messages` | دالة |
| `مينيسويجينت_موديل_كويري` | `minisweagent.Model.query` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل` | `minisweagent.models.test_models.DeterministicToolcallModel` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_إعداد` | `minisweagent.models.test_models.DeterministicToolcallModelConfig` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_جلب_تيمبلات_فارس` | `minisweagent.models.test_models.DeterministicToolcallModel.get_template_vars` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_سيرياليز` | `minisweagent.models.test_models.DeterministicToolcallModel.serialize` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_فورمات_ميساج` | `minisweagent.models.test_models.DeterministicToolcallModel.format_message` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.models.test_models.DeterministicToolcallModel.format_observation_messages` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_تولكال_موديل_كويري` | `minisweagent.models.test_models.DeterministicToolcallModel.query` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل` | `minisweagent.models.test_models.DeterministicResponseAPIToolcallModel` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_إعداد` | `minisweagent.models.test_models.DeterministicResponseAPIToolcallModelConfig` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_جلب_تيمبلات_فارس` | `minisweagent.models.test_models.DeterministicResponseAPIToolcallModel.get_template_vars` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_سيرياليز` | `minisweagent.models.test_models.DeterministicResponseAPIToolcallModel.serialize` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_فورمات_ميساج` | `minisweagent.models.test_models.DeterministicResponseAPIToolcallModel.format_message` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.models.test_models.DeterministicResponseAPIToolcallModel.format_observation_messages` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_ريسبونس_API_تولكال_موديل_كويري` | `minisweagent.models.test_models.DeterministicResponseAPIToolcallModel.query` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل` | `minisweagent.models.test_models.DeterministicModel` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_إعداد` | `minisweagent.models.test_models.DeterministicModelConfig` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_جلب_تيمبلات_فارس` | `minisweagent.models.test_models.DeterministicModel.get_template_vars` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_سيرياليز` | `minisweagent.models.test_models.DeterministicModel.serialize` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_فورمات_ميساج` | `minisweagent.models.test_models.DeterministicModel.format_message` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.models.test_models.DeterministicModel.format_observation_messages` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ديتيرمينيستيك_موديل_كويري` | `minisweagent.models.test_models.DeterministicModel.query` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ماك_اوتبوت` | `minisweagent.models.test_models.make_output` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ماك_تولكال_اوتبوت` | `minisweagent.models.test_models.make_toolcall_output` | دالة |
| `مينيسويجينت_موديلس_تيست_موديلس_ماك_ريسبونس_ابي_اوتبوت` | `minisweagent.models.test_models.make_response_api_output` | دالة |
| `مينيسويجينت_موديلس_جلب_موديل` | `minisweagent.models.get_model` | دالة |
| `مينيسويجينت_موديلس_جلب_موديل_اسم` | `minisweagent.models.get_model_name` | دالة |
| `مينيسويجينت_موديلس_جلب_موديل_كلاس` | `minisweagent.models.get_model_class` | دالة |
| `مينيسويجينت_موديلس_جلوبال_موديل_إحصاءات` | `minisweagent.models.GlobalModelStats` | دالة |
| `مينيسويجينت_موديلس_جلوبال_موديل_إحصاءات_أضف` | `minisweagent.models.GlobalModelStats.add` | دالة |
| `مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_API_خطأ` | `minisweagent.models.requesty_model.RequestyAPIError` | دالة |
| `مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_اوثينتيكاتيون_خطأ` | `minisweagent.models.requesty_model.RequestyAuthenticationError` | دالة |
| `مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_معدل_حد_خطأ` | `minisweagent.models.requesty_model.RequestyRateLimitError` | دالة |
| `مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل` | `minisweagent.models.requesty_model.RequestyModel` | دالة |
| `مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_إعداد` | `minisweagent.models.requesty_model.RequestyModelConfig` | دالة |
| `مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_جلب_تيمبلات_فارس` | `minisweagent.models.requesty_model.RequestyModel.get_template_vars` | دالة |
| `مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_سيرياليز` | `minisweagent.models.requesty_model.RequestyModel.serialize` | دالة |
| `مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_فورمات_ميساج` | `minisweagent.models.requesty_model.RequestyModel.format_message` | دالة |
| `مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.models.requesty_model.RequestyModel.format_observation_messages` | دالة |
| `مينيسويجينت_موديلس_ريكويستي_موديل_ريكويستي_موديل_كويري` | `minisweagent.models.requesty_model.RequestyModel.query` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_تيكستباسيد_موديل_ليتيلم_تيكستباسيد_موديل` | `minisweagent.models.litellm_textbased_model.LitellmTextbasedModel` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_تيكستباسيد_موديل_ليتيلم_تيكستباسيد_موديل_إعداد` | `minisweagent.models.litellm_textbased_model.LitellmTextbasedModelConfig` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_تيكستباسيد_موديل_ليتيلم_تيكستباسيد_موديل_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.models.litellm_textbased_model.LitellmTextbasedModel.format_observation_messages` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_ريسبونس_موديل_ليتيلم_ريسبونس_موديل` | `minisweagent.models.litellm_response_model.LitellmResponseModel` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_ريسبونس_موديل_ليتيلم_ريسبونس_موديل_إعداد` | `minisweagent.models.litellm_response_model.LitellmResponseModelConfig` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_ريسبونس_موديل_ليتيلم_ريسبونس_موديل_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.models.litellm_response_model.LitellmResponseModel.format_observation_messages` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_ريسبونس_موديل_ليتيلم_ريسبونس_موديل_كويري` | `minisweagent.models.litellm_response_model.LitellmResponseModel.query` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل` | `minisweagent.models.litellm_model.LitellmModel` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_إعداد` | `minisweagent.models.litellm_model.LitellmModelConfig` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_جلب_تيمبلات_فارس` | `minisweagent.models.litellm_model.LitellmModel.get_template_vars` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_سيرياليز` | `minisweagent.models.litellm_model.LitellmModel.serialize` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_فورمات_ميساج` | `minisweagent.models.litellm_model.LitellmModel.format_message` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.models.litellm_model.LitellmModel.format_observation_messages` | دالة |
| `مينيسويجينت_موديلس_ليتيلم_موديل_ليتيلم_موديل_كويري` | `minisweagent.models.litellm_model.LitellmModel.query` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_تيكستباسيد_موديل_افتح_راوتير_تيكستباسيد_موديل` | `minisweagent.models.openrouter_textbased_model.OpenRouterTextbasedModel` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_تيكستباسيد_موديل_افتح_راوتير_تيكستباسيد_موديل_إعداد` | `minisweagent.models.openrouter_textbased_model.OpenRouterTextbasedModelConfig` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_تيكستباسيد_موديل_افتح_راوتير_تيكستباسيد_موديل_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.models.openrouter_textbased_model.OpenRouterTextbasedModel.format_observation_messages` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_ريسبونس_موديل_افتح_راوتير_ريسبونس_موديل` | `minisweagent.models.openrouter_response_model.OpenRouterResponseModel` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_ريسبونس_موديل_افتح_راوتير_ريسبونس_موديل_إعداد` | `minisweagent.models.openrouter_response_model.OpenRouterResponseModelConfig` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_ريسبونس_موديل_افتح_راوتير_ريسبونس_موديل_فورمات_ميساج` | `minisweagent.models.openrouter_response_model.OpenRouterResponseModel.format_message` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_ريسبونس_موديل_افتح_راوتير_ريسبونس_موديل_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.models.openrouter_response_model.OpenRouterResponseModel.format_observation_messages` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_ريسبونس_موديل_افتح_راوتير_ريسبونس_موديل_كويري` | `minisweagent.models.openrouter_response_model.OpenRouterResponseModel.query` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_API_خطأ` | `minisweagent.models.openrouter_model.OpenRouterAPIError` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_اوثينتيكاتيون_خطأ` | `minisweagent.models.openrouter_model.OpenRouterAuthenticationError` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_معدل_حد_خطأ` | `minisweagent.models.openrouter_model.OpenRouterRateLimitError` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل` | `minisweagent.models.openrouter_model.OpenRouterModel` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_إعداد` | `minisweagent.models.openrouter_model.OpenRouterModelConfig` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_جلب_تيمبلات_فارس` | `minisweagent.models.openrouter_model.OpenRouterModel.get_template_vars` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_سيرياليز` | `minisweagent.models.openrouter_model.OpenRouterModel.serialize` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_فورمات_ميساج` | `minisweagent.models.openrouter_model.OpenRouterModel.format_message` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.models.openrouter_model.OpenRouterModel.format_observation_messages` | دالة |
| `مينيسويجينت_موديلس_وبينراوتير_موديل_افتح_راوتير_موديل_كويري` | `minisweagent.models.openrouter_model.OpenRouterModel.query` | دالة |
| `مينيسويجينت_موديلس_وتيلس_إعادة_محاولة_إعادة_محاولة` | `minisweagent.models.utils.retry.retry` | دالة |
| `مينيسويجينت_موديلس_وتيلس_اكتيونس_تولكال_بارس_تولكال_اكتيونس` | `minisweagent.models.utils.actions_toolcall.parse_toolcall_actions` | دالة |
| `مينيسويجينت_موديلس_وتيلس_اكتيونس_تولكال_ريسبونس_بارس_تولكال_اكتيونس_ريسبونس` | `minisweagent.models.utils.actions_toolcall_response.parse_toolcall_actions_response` | دالة |
| `مينيسويجينت_موديلس_وتيلس_اكتيونس_تولكال_ريسبونس_فورمات_تولكال_وبسيرفاتيون_ميساجيس` | `minisweagent.models.utils.actions_toolcall_response.format_toolcall_observation_messages` | دالة |
| `مينيسويجينت_موديلس_وتيلس_اكتيونس_تولكال_ريسبونس_فينيش_ريسون_فروم_ريسبونسيس_ابي` | `minisweagent.models.utils.actions_toolcall_response.finish_reason_from_responses_api` | دالة |
| `مينيسويجينت_موديلس_وتيلس_اكتيونس_تولكال_فورمات_تولكال_وبسيرفاتيون_ميساجيس` | `minisweagent.models.utils.actions_toolcall.format_toolcall_observation_messages` | دالة |
| `مينيسويجينت_موديلس_وتيلس_اكتيونس_نص_بارس_ريجيكس_اكتيونس` | `minisweagent.models.utils.actions_text.parse_regex_actions` | دالة |
| `مينيسويجينت_موديلس_وتيلس_اكتيونس_نص_فورمات_وبسيرفاتيون_ميساجيس` | `minisweagent.models.utils.actions_text.format_observation_messages` | دالة |
| `مينيسويجينت_موديلس_وتيلس_ذاكرة_مؤقتة_كونترول_ضبط_ذاكرة_مؤقتة_كونترول` | `minisweagent.models.utils.cache_control.set_cache_control` | دالة |
| `مينيسويجينت_موديلس_وتيلس_كونتينت_نص_جلب_كونتينت_نص` | `minisweagent.models.utils.content_string.get_content_string` | دالة |
| `مينيسويجينت_موديلس_وتيلس_وبيني_مولتيمودال_يكسباند_مولتيمودال_كونتينت` | `minisweagent.models.utils.openai_multimodal.expand_multimodal_content` | دالة |
| `مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل` | `minisweagent.models.extra.roulette.RouletteModel` | دالة |
| `مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل_إعداد` | `minisweagent.models.extra.roulette.RouletteModelConfig` | دالة |
| `مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل_جلب_تيمبلات_فارس` | `minisweagent.models.extra.roulette.RouletteModel.get_template_vars` | دالة |
| `مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل_سيرياليز` | `minisweagent.models.extra.roulette.RouletteModel.serialize` | دالة |
| `مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل_سيليكت_موديل` | `minisweagent.models.extra.roulette.RouletteModel.select_model` | دالة |
| `مينيسويجينت_موديلس_يكسترا_راوليت_راوليت_موديل_كويري` | `minisweagent.models.extra.roulette.RouletteModel.query` | دالة |
| `مينيسويجينت_موديلس_يكسترا_راوليت_ينتيرليفينج_موديل` | `minisweagent.models.extra.roulette.InterleavingModel` | دالة |
| `مينيسويجينت_موديلس_يكسترا_راوليت_ينتيرليفينج_موديل_إعداد` | `minisweagent.models.extra.roulette.InterleavingModelConfig` | دالة |
| `مينيسويجينت_موديلس_يكسترا_راوليت_ينتيرليفينج_موديل_سيليكت_موديل` | `minisweagent.models.extra.roulette.InterleavingModel.select_model` | دالة |
| `مينيسويجينت_وتيلس_سجل_أضف_ملف_هاندلير` | `minisweagent.utils.log.add_file_handler` | دالة |
| `مينيسويجينت_وتيلس_سيرياليز_ريكورسيف_ميرج` | `minisweagent.utils.serialize.recursive_merge` | دالة |
| `مينيسويجينت_يكسيبتيونس_سوبميتيد` | `minisweagent.exceptions.Submitted` | دالة |
| `مينيسويجينت_يكسيبتيونس_فورمات_خطأ` | `minisweagent.exceptions.FormatError` | دالة |
| `مينيسويجينت_يكسيبتيونس_ليميتس_يكسيديد` | `minisweagent.exceptions.LimitsExceeded` | دالة |
| `مينيسويجينت_يكسيبتيونس_وسير_ينتيروبتيون` | `minisweagent.exceptions.UserInterruption` | دالة |
| `مينيسويجينت_يكسيبتيونس_وقت_يكسيديد` | `minisweagent.exceptions.TimeExceeded` | دالة |
| `مينيسويجينت_يكسيبتيونس_ينتيروبت_اجينت_فلو` | `minisweagent.exceptions.InterruptAgentFlow` | دالة |
| `مينيسويجينت_ينفيرونمينت` | `minisweagent.Environment` | دالة |
| `مينيسويجينت_ينفيرونمينت_جلب_تيمبلات_فارس` | `minisweagent.Environment.get_template_vars` | دالة |
| `مينيسويجينت_ينفيرونمينت_سيرياليز` | `minisweagent.Environment.serialize` | دالة |
| `مينيسويجينت_ينفيرونمينت_يكسيكوت` | `minisweagent.Environment.execute` | دالة |
| `مينيسويجينت_ينفيرونمينتس_جلب_ينفيرونمينت` | `minisweagent.environments.get_environment` | دالة |
| `مينيسويجينت_ينفيرونمينتس_جلب_ينفيرونمينت_كلاس` | `minisweagent.environments.get_environment_class` | دالة |
| `مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت` | `minisweagent.environments.docker.DockerEnvironment` | دالة |
| `مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت_إعداد` | `minisweagent.environments.docker.DockerEnvironmentConfig` | دالة |
| `مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت_جلب_تيمبلات_فارس` | `minisweagent.environments.docker.DockerEnvironment.get_template_vars` | دالة |
| `مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت_سيرياليز` | `minisweagent.environments.docker.DockerEnvironment.serialize` | دالة |
| `مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت_كلينوب` | `minisweagent.environments.docker.DockerEnvironment.cleanup` | دالة |
| `مينيسويجينت_ينفيرونمينتس_دوكير_دوكير_ينفيرونمينت_يكسيكوت` | `minisweagent.environments.docker.DockerEnvironment.execute` | دالة |
| `مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت` | `minisweagent.environments.singularity.SingularityEnvironment` | دالة |
| `مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت_إعداد` | `minisweagent.environments.singularity.SingularityEnvironmentConfig` | دالة |
| `مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت_جلب_تيمبلات_فارس` | `minisweagent.environments.singularity.SingularityEnvironment.get_template_vars` | دالة |
| `مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت_سيرياليز` | `minisweagent.environments.singularity.SingularityEnvironment.serialize` | دالة |
| `مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت_كلينوب` | `minisweagent.environments.singularity.SingularityEnvironment.cleanup` | دالة |
| `مينيسويجينت_ينفيرونمينتس_سينجولاريتي_سينجولاريتي_ينفيرونمينت_يكسيكوت` | `minisweagent.environments.singularity.SingularityEnvironment.execute` | دالة |
| `مينيسويجينت_ينفيرونمينتس_لوكال_لوكال_ينفيرونمينت` | `minisweagent.environments.local.LocalEnvironment` | دالة |
| `مينيسويجينت_ينفيرونمينتس_لوكال_لوكال_ينفيرونمينت_إعداد` | `minisweagent.environments.local.LocalEnvironmentConfig` | دالة |
| `مينيسويجينت_ينفيرونمينتس_لوكال_لوكال_ينفيرونمينت_جلب_تيمبلات_فارس` | `minisweagent.environments.local.LocalEnvironment.get_template_vars` | دالة |
| `مينيسويجينت_ينفيرونمينتس_لوكال_لوكال_ينفيرونمينت_سيرياليز` | `minisweagent.environments.local.LocalEnvironment.serialize` | دالة |
| `مينيسويجينت_ينفيرونمينتس_لوكال_لوكال_ينفيرونمينت_يكسيكوت` | `minisweagent.environments.local.LocalEnvironment.execute` | دالة |
| `مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت` | `minisweagent.environments.extra.bubblewrap.BubblewrapEnvironment` | دالة |
| `مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت_إعداد` | `minisweagent.environments.extra.bubblewrap.BubblewrapEnvironmentConfig` | دالة |
| `مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت_جلب_تيمبلات_فارس` | `minisweagent.environments.extra.bubblewrap.BubblewrapEnvironment.get_template_vars` | دالة |
| `مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت_سيرياليز` | `minisweagent.environments.extra.bubblewrap.BubblewrapEnvironment.serialize` | دالة |
| `مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت_كلينوب` | `minisweagent.environments.extra.bubblewrap.BubblewrapEnvironment.cleanup` | دالة |
| `مينيسويجينت_ينفيرونمينتس_يكسترا_بوبليوراب_بوبليوراب_ينفيرونمينت_يكسيكوت` | `minisweagent.environments.extra.bubblewrap.BubblewrapEnvironment.execute` | دالة |
| `مينيسويجينت_موديلس_وتيلس_وبيني_مولتيمودال_افتراضي_مولتيمودال_REGEX` | `minisweagent.models.utils.openai_multimodal.DEFAULT_MULTIMODAL_REGEX` | ثابت |
