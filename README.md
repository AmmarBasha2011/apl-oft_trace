# مكتبة oft_trace للغة APL

مكتبة oft_trace للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oft_trace`.

## التثبيت

```
عمار مكتبة تحميل oft_trace
```

أو من داخل مشروعك:

```apl
استورد oft_trace
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oft_trace`، فلازم تكون متسطبة:

```
pip install oft-trace
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 24، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وفت_تراك_اناليزير_تراك_اناليزير` | `oft_trace.analyzer.TraceAnalyzer` | دالة |
| `وفت_تراك_اناليزير_تراك_اناليزير_جلب_عنصر_حسب_يد` | `oft_trace.analyzer.TraceAnalyzer.get_item_by_id` | دالة |
| `وفت_تراك_اناليزير_تراك_اناليزير_جلب_فيرسيون_ميسماتش_ديتيلس` | `oft_trace.analyzer.TraceAnalyzer.get_version_mismatch_details` | دالة |
| `وفت_تراك_اناليزير_تراك_اناليزير_ديتيرمين_فيلور_ريسونس` | `oft_trace.analyzer.TraceAnalyzer.determine_failure_reasons` | دالة |
| `وفت_تراك_اناليزير_تراك_اناليزير_عدد_كوفيراج_حسب_دوكتيب` | `oft_trace.analyzer.TraceAnalyzer.count_coverage_by_doctype` | دالة |
| `وفت_تراك_اناليزير_تراك_اناليزير_كاتيجوريز_عناصر_حسب_كوفيراج` | `oft_trace.analyzer.TraceAnalyzer.categorize_items_by_coverage` | دالة |
| `وفت_تراك_اناليزير_تراك_اناليزير_هل_فيرسيون_ميسماتش` | `oft_trace.analyzer.TraceAnalyzer.is_version_mismatch` | دالة |
| `وفت_تراك_بارسير_بارس_اسبيك_ملف` | `oft_trace.parser.parse_aspec_file` | دالة |
| `وفت_تراك_بارسير_بارس_سبيك_وبجيكت` | `oft_trace.parser.parse_spec_object` | دالة |
| `وفت_تراك_بارسير_بويلد_ريلاتيونشيب_مابس` | `oft_trace.parser.build_relationship_maps` | دالة |
| `وفت_تراك_بارسير_يدينتيفي_بروكين_تشينس` | `oft_trace.parser.identify_broken_chains` | دالة |
| `وفت_تراك_ريبورتير_اناليز_اند_ديسبلي_فيلور` | `oft_trace.reporter.analyze_and_display_failure` | دالة |
| `وفت_تراك_ريبورتير_برينت_ريبورت_هيدير` | `oft_trace.reporter.print_report_header` | دالة |
| `وفت_تراك_ريبورتير_ديسبلي_كوفيراج_سوماري` | `oft_trace.reporter.display_coverage_summary` | دالة |
| `وفت_تراك_فيسواليزير_إنشاء_اسي_سلسلة` | `oft_trace.visualizer.create_ascii_chain` | دالة |
| `وفت_تراك_فيسواليزير_إنشاء_ريتش_تري` | `oft_trace.visualizer.create_rich_tree` | دالة |
| `وفت_تراك_كلي_تراك` | `oft_trace.cli.trace` | دالة |
| `وفت_تراك_كلي_تراك_فيلوريس` | `oft_trace.cli.trace_failures` | دالة |
| `وفت_تراك_كلي_قائمة_عناصر` | `oft_trace.cli.list_items` | دالة |
| `وفت_تراك_كلي_مين` | `oft_trace.cli.main` | دالة |
| `وفت_تراك_موديلس_سبيك_عنصر` | `oft_trace.models.SpecItem` | دالة |
| `وفت_تراك_موديلس_سبيك_عنصر_جلب_فيرسيون_ميسماتشيس` | `oft_trace.models.SpecItem.get_version_mismatches` | دالة |
| `وفت_تراك_موديلس_سبيك_عنصر_جلب_ونكوفيريد_أنواع` | `oft_trace.models.SpecItem.get_uncovered_types` | دالة |
| `وفت_تراك_مين_مين` | `oft_trace.main.main` | دالة |
