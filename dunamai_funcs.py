"""مولّد تلقائياً — مكتبة dunamai لـ APL.

مكتبة dunamai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dunamai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DUNAMAI_FUNCS = {
    "دونامي_باتيرن": "dunamai.Pattern",
    "دونامي_باتيرن_بارس": "dunamai.Pattern.parse",
    "دونامي_باتيرن_ريجيكس": "dunamai.Pattern.regex",
    "دونامي_بومب_فيرسيون": "dunamai.bump_version",
    "دونامي_تشيك_فيرسيون": "dunamai.check_version",
    "دونامي_جلب_فيرسيون": "dunamai.get_version",
    "دونامي_ستيل": "dunamai.Style",
    "دونامي_سيرياليز_بفب": "dunamai.serialize_pvp",
    "دونامي_سيرياليز_بيب_440": "dunamai.serialize_pep440",
    "دونامي_سيرياليز_سيمفير": "dunamai.serialize_semver",
    "دونامي_فكس": "dunamai.Vcs",
    "دونامي_فيرسيون": "dunamai.Version",
    "دونامي_فيرسيون_بارس": "dunamai.Version.parse",
    "دونامي_فيرسيون_بومب": "dunamai.Version.bump",
    "دونامي_فيرسيون_سيرياليز": "dunamai.Version.serialize",
    "دونامي_فيرسيون_فروم_أي_فكس": "dunamai.Version.from_any_vcs",
    "دونامي_فيرسيون_فروم_بازار": "dunamai.Version.from_bazaar",
    "دونامي_فيرسيون_فروم_بيجول": "dunamai.Version.from_pijul",
    "دونامي_فيرسيون_فروم_جيت": "dunamai.Version.from_git",
    "دونامي_فيرسيون_فروم_داركس": "dunamai.Version.from_darcs",
    "دونامي_فيرسيون_فروم_سوبفيرسيون": "dunamai.Version.from_subversion",
    "دونامي_فيرسيون_فروم_فكس": "dunamai.Version.from_vcs",
    "دونامي_فيرسيون_فروم_فوسيل": "dunamai.Version.from_fossil",
    "دونامي_فيرسيون_فروم_ميركوريال": "dunamai.Version.from_mercurial",
    "دونامي_كونسيرن": "dunamai.Concern",
    "دونامي_كونسيرن_ميساج": "dunamai.Concern.message",
}

DUNAMAI_CONSTS = {
    "دونامي_فيرسيون_ساورك_باتيرن": "dunamai.VERSION_SOURCE_PATTERN",
}

IMPORT_MODULES = ['dunamai']
IMPORT_CHECK = r"(?<![\w.])(?:dunamai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DUNAMAI_HELP = [
    "# dunamai - مكتبة dunamai للغة APL",
]

_DUNAMAI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dunamai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DUNAMAI_CONSTS:
        return DUNAMAI_CONSTS[word]
    if word in DUNAMAI_FUNCS:
        return DUNAMAI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DUNAMAI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DUNAMAI_TOKEN.sub(_dunamai_replace, text)
