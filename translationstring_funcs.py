"""مولّد تلقائياً — مكتبة translationstring لـ APL.

مكتبة translationstring للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية translationstring، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRANSLATIONSTRING_FUNCS = {
    "ترانسلاتيونسترينج_بلوراليزير": "translationstring.Pluralizer",
    "ترانسلاتيونسترينج_ترانسلاتور": "translationstring.Translator",
    "ترانسلاتيونسترينج_ترجمة_نص": "translationstring.TranslationString",
    "ترانسلاتيونسترينج_ترجمة_نص_فاكتوري": "translationstring.TranslationStringFactory",
    "ترانسلاتيونسترينج_ترجمة_نص_ينتيربولات": "translationstring.TranslationString.interpolate",
    "ترانسلاتيونسترينج_تشاميليون_ترانسلات": "translationstring.ChameleonTranslate",
    "ترانسلاتيونسترينج_دوجيتيكست_بوليسي": "translationstring.dugettext_policy",
    "ترانسلاتيونسترينج_دونجيتيكست_بوليسي": "translationstring.dungettext_policy",
    "ترانسلاتيونسترينج_كومبات_و": "translationstring.compat.u",
    "ترانسلاتيونسترينج_وجيتيكست_بوليسي": "translationstring.ugettext_policy",
    "ترانسلاتيونسترينج_ونجيتيكست_بوليسي": "translationstring.ungettext_policy",
}

TRANSLATIONSTRING_CONSTS = {
    "ترانسلاتيونسترينج_NAME_RE": "translationstring.NAME_RE",
    "ترانسلاتيونسترينج_PY3": "translationstring.PY3",
    "ترانسلاتيونسترينج_كومبات_PY3": "translationstring.compat.PY3",
    "ترانسلاتيونسترينج_كونتيكست_MASK": "translationstring.CONTEXT_MASK",
}

IMPORT_MODULES = ['translationstring', 'translationstring.compat']
IMPORT_CHECK = r"(?<![\w.])(?:translationstring)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRANSLATIONSTRING_HELP = [
    "# translationstring - مكتبة translationstring للغة APL",
]

_TRANSLATIONSTRING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _translationstring_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRANSLATIONSTRING_CONSTS:
        return TRANSLATIONSTRING_CONSTS[word]
    if word in TRANSLATIONSTRING_FUNCS:
        return TRANSLATIONSTRING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRANSLATIONSTRING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRANSLATIONSTRING_TOKEN.sub(_translationstring_replace, text)
