"""مولّد تلقائياً — مكتبة xpinyin لـ APL.

مكتبة xpinyin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xpinyin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XPINYIN_FUNCS = {
    "كسبينين_بينين": "xpinyin.Pinyin",
    "كسبينين_بينين_جلب_بينين": "xpinyin.Pinyin.get_pinyin",
    "كسبينين_بينين_جلب_بينينس": "xpinyin.Pinyin.get_pinyins",
    "كسبينين_بينين_جلب_ينيتيال": "xpinyin.Pinyin.get_initial",
    "كسبينين_بينين_جلب_ينيتيالس": "xpinyin.Pinyin.get_initials",
    "كسبينين_بينين_ديكود_بينين": "xpinyin.Pinyin.decode_pinyin",
    "كسبينين_بينين_كونفيرت_بينين": "xpinyin.Pinyin.convert_pinyin",
    "كسبينين_كومبس_جلب_كومبس": "xpinyin.combs.get_combs",
}

XPINYIN_CONSTS = {
}

IMPORT_MODULES = ['xpinyin', 'xpinyin.combs']
IMPORT_CHECK = r"(?<![\w.])(?:xpinyin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XPINYIN_HELP = [
    "# xpinyin - مكتبة xpinyin للغة APL",
]

_XPINYIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xpinyin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XPINYIN_CONSTS:
        return XPINYIN_CONSTS[word]
    if word in XPINYIN_FUNCS:
        return XPINYIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XPINYIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XPINYIN_TOKEN.sub(_xpinyin_replace, text)
