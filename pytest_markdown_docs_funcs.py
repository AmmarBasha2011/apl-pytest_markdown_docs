"""مولّد تلقائياً — مكتبة pytest_markdown_docs لـ APL.

مكتبة pytest_markdown_docs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_markdown_docs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_MARKDOWN_DOCS_FUNCS = {
    "مكتبة_بلوجين_بارس_سوبيرفينسيس_بلوك_معلومات": "pytest_markdown_docs.plugin.parse_superfences_block_info",
    "مكتبة_بلوجين_بيتيست_ادهوكس": "pytest_markdown_docs.plugin.pytest_addhooks",
    "مكتبة_بلوجين_بيتيست_ادوبتيون": "pytest_markdown_docs.plugin.pytest_addoption",
    "مكتبة_بلوجين_بيتيست_كوليكت_ملف": "pytest_markdown_docs.plugin.pytest_collect_file",
    "مكتبة_بلوجين_بيتيست_كونفيجور": "pytest_markdown_docs.plugin.pytest_configure",
    "مكتبة_بلوجين_بيتيست_ماركدون_دوكس_ماركدون_يت": "pytest_markdown_docs.plugin.pytest_markdown_docs_markdown_it",
    "مكتبة_بلوجين_جلب_بريفيكسيد_سترينجس": "pytest_markdown_docs.plugin.get_prefixed_strings",
    "مكتبة_بلوجين_جلب_دوكسترينج_بدء_سطر": "pytest_markdown_docs.plugin.get_docstring_start_line",
    "مكتبة_بلوجين_فينك_سينتاكس": "pytest_markdown_docs.plugin.FenceSyntax",
    "مكتبة_بلوجين_ماركدون_دوكسترينج_كود_مودول": "pytest_markdown_docs.plugin.MarkdownDocstringCodeModule",
    "مكتبة_بلوجين_ماركدون_دوكسترينج_كود_مودول_جد_وبجيكت_تيستس_ريكورسيف": "pytest_markdown_docs.plugin.MarkdownDocstringCodeModule.find_object_tests_recursive",
    "مكتبة_بلوجين_ماركدون_دوكسترينج_كود_مودول_كوليكت": "pytest_markdown_docs.plugin.MarkdownDocstringCodeModule.collect",
    "مكتبة_بلوجين_ماركدون_نص_ملف": "pytest_markdown_docs.plugin.MarkdownTextFile",
    "مكتبة_بلوجين_ماركدون_نص_ملف_كوليكت": "pytest_markdown_docs.plugin.MarkdownTextFile.collect",
    "مكتبة_بلوجين_ماركدون_ينلين_بيثون_عنصر": "pytest_markdown_docs.plugin.MarkdownInlinePythonItem",
    "مكتبة_بلوجين_ماركدون_ينلين_بيثون_عنصر_رونتيست": "pytest_markdown_docs.plugin.MarkdownInlinePythonItem.runtest",
    "مكتبة_بلوجين_ماركدون_ينلين_بيثون_عنصر_ريبر_فيلور": "pytest_markdown_docs.plugin.MarkdownInlinePythonItem.repr_failure",
    "مكتبة_بلوجين_ماركدون_ينلين_بيثون_عنصر_ريبورتينفو": "pytest_markdown_docs.plugin.MarkdownInlinePythonItem.reportinfo",
    "مكتبة_بلوجين_ماركدون_ينلين_بيثون_عنصر_سيتوب": "pytest_markdown_docs.plugin.MarkdownInlinePythonItem.setup",
    "مكتبة_بلوجين_هل_مدكس_كومينت": "pytest_markdown_docs.plugin.is_mdx_comment",
    "مكتبة_بلوجين_يكستراكت_خيارات_فروم_مدكس_كومينت": "pytest_markdown_docs.plugin.extract_options_from_mdx_comment",
    "مكتبة_بلوجين_يكستراكت_فينك_تيستس": "pytest_markdown_docs.plugin.extract_fence_tests",
    "مكتبة_ديفينيتيونس_فينك_تيست_ديفينيتيون": "pytest_markdown_docs.definitions.FenceTestDefinition",
    "مكتبة_ديفينيتيونس_وبجيكت_تيست_ديفينيتيون": "pytest_markdown_docs.definitions.ObjectTestDefinition",
    "مكتبة_هوكس_بيتيست_ماركدون_دوكس_جلوبالس": "pytest_markdown_docs.hooks.pytest_markdown_docs_globals",
    "مكتبة_هوكس_بيتيست_ماركدون_دوكس_ماركدون_يت": "pytest_markdown_docs.hooks.pytest_markdown_docs_markdown_it",
}

PYTEST_MARKDOWN_DOCS_CONSTS = {
    "مكتبة_بلوجين_ماركير_NAME": "pytest_markdown_docs.plugin.MARKER_NAME",
}

IMPORT_MODULES = ['pytest_markdown_docs', 'pytest_markdown_docs.definitions', 'pytest_markdown_docs.hooks', 'pytest_markdown_docs.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_markdown_docs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_MARKDOWN_DOCS_HELP = [
    "# pytest_markdown_docs - مكتبة pytest_markdown_docs للغة APL",
]

_PYTEST_MARKDOWN_DOCS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_markdown_docs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_MARKDOWN_DOCS_CONSTS:
        return PYTEST_MARKDOWN_DOCS_CONSTS[word]
    if word in PYTEST_MARKDOWN_DOCS_FUNCS:
        return PYTEST_MARKDOWN_DOCS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_MARKDOWN_DOCS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_MARKDOWN_DOCS_TOKEN.sub(_pytest_markdown_docs_replace, text)
