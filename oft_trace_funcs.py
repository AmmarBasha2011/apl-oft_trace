"""مولّد تلقائياً — مكتبة oft_trace لـ APL.

مكتبة oft_trace للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oft_trace، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OFT_TRACE_FUNCS = {
    "وفت_تراك_اناليزير_تراك_اناليزير": "oft_trace.analyzer.TraceAnalyzer",
    "وفت_تراك_اناليزير_تراك_اناليزير_جلب_عنصر_حسب_يد": "oft_trace.analyzer.TraceAnalyzer.get_item_by_id",
    "وفت_تراك_اناليزير_تراك_اناليزير_جلب_فيرسيون_ميسماتش_ديتيلس": "oft_trace.analyzer.TraceAnalyzer.get_version_mismatch_details",
    "وفت_تراك_اناليزير_تراك_اناليزير_ديتيرمين_فيلور_ريسونس": "oft_trace.analyzer.TraceAnalyzer.determine_failure_reasons",
    "وفت_تراك_اناليزير_تراك_اناليزير_عدد_كوفيراج_حسب_دوكتيب": "oft_trace.analyzer.TraceAnalyzer.count_coverage_by_doctype",
    "وفت_تراك_اناليزير_تراك_اناليزير_كاتيجوريز_عناصر_حسب_كوفيراج": "oft_trace.analyzer.TraceAnalyzer.categorize_items_by_coverage",
    "وفت_تراك_اناليزير_تراك_اناليزير_هل_فيرسيون_ميسماتش": "oft_trace.analyzer.TraceAnalyzer.is_version_mismatch",
    "وفت_تراك_بارسير_بارس_اسبيك_ملف": "oft_trace.parser.parse_aspec_file",
    "وفت_تراك_بارسير_بارس_سبيك_وبجيكت": "oft_trace.parser.parse_spec_object",
    "وفت_تراك_بارسير_بويلد_ريلاتيونشيب_مابس": "oft_trace.parser.build_relationship_maps",
    "وفت_تراك_بارسير_يدينتيفي_بروكين_تشينس": "oft_trace.parser.identify_broken_chains",
    "وفت_تراك_ريبورتير_اناليز_اند_ديسبلي_فيلور": "oft_trace.reporter.analyze_and_display_failure",
    "وفت_تراك_ريبورتير_برينت_ريبورت_هيدير": "oft_trace.reporter.print_report_header",
    "وفت_تراك_ريبورتير_ديسبلي_كوفيراج_سوماري": "oft_trace.reporter.display_coverage_summary",
    "وفت_تراك_فيسواليزير_إنشاء_اسي_سلسلة": "oft_trace.visualizer.create_ascii_chain",
    "وفت_تراك_فيسواليزير_إنشاء_ريتش_تري": "oft_trace.visualizer.create_rich_tree",
    "وفت_تراك_كلي_تراك": "oft_trace.cli.trace",
    "وفت_تراك_كلي_تراك_فيلوريس": "oft_trace.cli.trace_failures",
    "وفت_تراك_كلي_قائمة_عناصر": "oft_trace.cli.list_items",
    "وفت_تراك_كلي_مين": "oft_trace.cli.main",
    "وفت_تراك_موديلس_سبيك_عنصر": "oft_trace.models.SpecItem",
    "وفت_تراك_موديلس_سبيك_عنصر_جلب_فيرسيون_ميسماتشيس": "oft_trace.models.SpecItem.get_version_mismatches",
    "وفت_تراك_موديلس_سبيك_عنصر_جلب_ونكوفيريد_أنواع": "oft_trace.models.SpecItem.get_uncovered_types",
    "وفت_تراك_مين_مين": "oft_trace.main.main",
}

OFT_TRACE_CONSTS = {
}

IMPORT_MODULES = ['oft_trace', 'oft_trace.analyzer', 'oft_trace.cli', 'oft_trace.main', 'oft_trace.models', 'oft_trace.parser', 'oft_trace.reporter', 'oft_trace.visualizer']
IMPORT_CHECK = r"(?<![\w.])(?:oft_trace)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OFT_TRACE_HELP = [
    "# oft_trace - مكتبة oft_trace للغة APL",
]

_OFT_TRACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oft_trace_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OFT_TRACE_CONSTS:
        return OFT_TRACE_CONSTS[word]
    if word in OFT_TRACE_FUNCS:
        return OFT_TRACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OFT_TRACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OFT_TRACE_TOKEN.sub(_oft_trace_replace, text)
