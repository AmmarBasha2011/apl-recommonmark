"""مولّد تلقائياً — مكتبة recommonmark لـ APL.

مكتبة recommonmark للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية recommonmark، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RECOMMONMARK_FUNCS = {
    "ريكومونمارك_بارسير_كومون_مارك_بارسير": "recommonmark.parser.CommonMarkParser",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_أضف_سيكتيون": "recommonmark.parser.CommonMarkParser.add_section",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_افتراضي_ديبارت": "recommonmark.parser.CommonMarkParser.default_depart",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_افتراضي_فيسيت": "recommonmark.parser.CommonMarkParser.default_visit",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_بارس": "recommonmark.parser.CommonMarkParser.parse",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_ديبارت_لينك": "recommonmark.parser.CommonMarkParser.depart_link",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_ديبارت_هيدينج": "recommonmark.parser.CommonMarkParser.depart_heading",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_سيتوب_سيكتيونس": "recommonmark.parser.CommonMarkParser.setup_sections",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_باراجراف": "recommonmark.parser.CommonMarkParser.visit_paragraph",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_بلوك_كوت": "recommonmark.parser.CommonMarkParser.visit_block_quote",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_ثيماتيك_بريك": "recommonmark.parser.CommonMarkParser.visit_thematic_break",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_سترونج": "recommonmark.parser.CommonMarkParser.visit_strong",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_سوفتبريك": "recommonmark.parser.CommonMarkParser.visit_softbreak",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_عنصر": "recommonmark.parser.CommonMarkParser.visit_item",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_قائمة": "recommonmark.parser.CommonMarkParser.visit_list",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_كود": "recommonmark.parser.CommonMarkParser.visit_code",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_كود_بلوك": "recommonmark.parser.CommonMarkParser.visit_code_block",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_لينك": "recommonmark.parser.CommonMarkParser.visit_link",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_لينيبريك": "recommonmark.parser.CommonMarkParser.visit_linebreak",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_نص": "recommonmark.parser.CommonMarkParser.visit_text",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_هتمل": "recommonmark.parser.CommonMarkParser.visit_html",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_هتمل_بلوك": "recommonmark.parser.CommonMarkParser.visit_html_block",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_هتمل_ينلين": "recommonmark.parser.CommonMarkParser.visit_html_inline",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_هيدينج": "recommonmark.parser.CommonMarkParser.visit_heading",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_يماج": "recommonmark.parser.CommonMarkParser.visit_image",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_فيسيت_يمف": "recommonmark.parser.CommonMarkParser.visit_emph",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_كونفيرت_است": "recommonmark.parser.CommonMarkParser.convert_ast",
    "ريكومونمارك_بارسير_كومون_مارك_بارسير_هل_سيكتيون_ليفيل": "recommonmark.parser.CommonMarkParser.is_section_level",
    "ريكومونمارك_ترانسفورم_اوتو_ستروكتيفي": "recommonmark.transform.AutoStructify",
    "ريكومونمارك_ترانسفورم_اوتو_ستروكتيفي_ابلي": "recommonmark.transform.AutoStructify.apply",
    "ريكومونمارك_ترانسفورم_اوتو_ستروكتيفي_اوتو_توك_تري": "recommonmark.transform.AutoStructify.auto_toc_tree",
    "ريكومونمارك_ترانسفورم_اوتو_ستروكتيفي_اوتو_كود_بلوك": "recommonmark.transform.AutoStructify.auto_code_block",
    "ريكومونمارك_ترانسفورم_اوتو_ستروكتيفي_اوتو_ينلين_كود": "recommonmark.transform.AutoStructify.auto_inline_code",
    "ريكومونمارك_ترانسفورم_اوتو_ستروكتيفي_بارس_ريف": "recommonmark.transform.AutoStructify.parse_ref",
    "ريكومونمارك_ترانسفورم_اوتو_ستروكتيفي_ترافيرس": "recommonmark.transform.AutoStructify.traverse",
    "ريكومونمارك_ترانسفورم_اوتو_ستروكتيفي_جد_ريبلاك": "recommonmark.transform.AutoStructify.find_replace",
    "ريكومونمارك_ستاتيس_دومي_حالة_ماتشين": "recommonmark.states.DummyStateMachine",
    "ريكومونمارك_ستاتيس_دومي_حالة_ماتشين_جلب_ساورك_اند_سطر": "recommonmark.states.DummyStateMachine.get_source_and_line",
    "ريكومونمارك_ستاتيس_دومي_حالة_ماتشين_ريسيت": "recommonmark.states.DummyStateMachine.reset",
    "ريكومونمارك_ستاتيس_دومي_حالة_ماتشين_شغّل_ديريكتيف": "recommonmark.states.DummyStateMachine.run_directive",
    "ريكومونمارك_ستاتيس_دومي_حالة_ماتشين_شغّل_رول": "recommonmark.states.DummyStateMachine.run_role",
    "ريكومونمارك_سكريبتس_كم_2_بسيودوكسمل": "recommonmark.scripts.cm2pseudoxml",
    "ريكومونمارك_سكريبتس_كم_2_كسمل": "recommonmark.scripts.cm2xml",
    "ريكومونمارك_سكريبتس_كم_2_كسيتيكس": "recommonmark.scripts.cm2xetex",
    "ريكومونمارك_سكريبتس_كم_2_لاتيكس": "recommonmark.scripts.cm2latex",
    "ريكومونمارك_سكريبتس_كم_2_مان": "recommonmark.scripts.cm2man",
    "ريكومونمارك_سكريبتس_كم_2_هتمل": "recommonmark.scripts.cm2html",
    "ريكومونمارك_سيتوب": "recommonmark.setup",
}

RECOMMONMARK_CONSTS = {
}

IMPORT_MODULES = ['recommonmark', 'recommonmark.parser', 'recommonmark.scripts', 'recommonmark.states', 'recommonmark.transform']
IMPORT_CHECK = r"(?<![\w.])(?:recommonmark)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RECOMMONMARK_HELP = [
    "# recommonmark - مكتبة recommonmark للغة APL",
]

_RECOMMONMARK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _recommonmark_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RECOMMONMARK_CONSTS:
        return RECOMMONMARK_CONSTS[word]
    if word in RECOMMONMARK_FUNCS:
        return RECOMMONMARK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RECOMMONMARK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RECOMMONMARK_TOKEN.sub(_recommonmark_replace, text)
