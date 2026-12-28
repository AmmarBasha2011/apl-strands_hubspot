"""مولّد تلقائياً — مكتبة strands_hubspot لـ APL.

مكتبة strands_hubspot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية strands_hubspot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRANDS_HUBSPOT_FUNCS = {
    "مكتبة_تيمبلاتيس_هوبسبوت_يكسامبليس_إنشاء_ديل_ويث_اسوسياتيونس_يكسامبل": "strands_hubspot.templates.hubspot_examples.create_deal_with_associations_example",
    "مكتبة_تيمبلاتيس_هوبسبوت_يكسامبليس_إنشاء_كونتاكت_يكسامبل": "strands_hubspot.templates.hubspot_examples.create_contact_example",
    "مكتبة_تيمبلاتيس_هوبسبوت_يكسامبليس_حدّث_ديل_ستاج_يكسامبل": "strands_hubspot.templates.hubspot_examples.update_deal_stage_example",
    "مكتبة_تيمبلاتيس_هوبسبوت_يكسامبليس_سيرتش_كواليفيد_ليدس_يكسامبل": "strands_hubspot.templates.hubspot_examples.search_qualified_leads_example",
    "مكتبة_تيمبلاتيس_هوبسبوت_يكسامبليس_سيرتش_كومبانيس_حسب_يندوستري_يكسامبل": "strands_hubspot.templates.hubspot_examples.search_companies_by_industry_example",
}

STRANDS_HUBSPOT_CONSTS = {
}

IMPORT_MODULES = ['strands_hubspot', 'strands_hubspot.hubspot', 'strands_hubspot.templates.hubspot_examples']
IMPORT_CHECK = r"(?<![\w.])(?:strands_hubspot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRANDS_HUBSPOT_HELP = [
    "# strands_hubspot - مكتبة strands_hubspot للغة APL",
]

_STRANDS_HUBSPOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _strands_hubspot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRANDS_HUBSPOT_CONSTS:
        return STRANDS_HUBSPOT_CONSTS[word]
    if word in STRANDS_HUBSPOT_FUNCS:
        return STRANDS_HUBSPOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRANDS_HUBSPOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRANDS_HUBSPOT_TOKEN.sub(_strands_hubspot_replace, text)
