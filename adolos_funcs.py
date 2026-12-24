"""مولّد تلقائياً — مكتبة adolos لـ APL.

مكتبة adolos للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adolos، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADOLOS_FUNCS = {
    "ادولوس_باجينا_ا_تيكستو_باجينا_ا_تيكستو": "adolos.pagina_a_texto.pagina_a_texto",
    "ادولوس_باجينا_ا_تيكستو_دومينيو": "adolos.pagina_a_texto.dominio",
    "ادولوس_باجينا_ا_تيكستو_ديستينو": "adolos.pagina_a_texto.destino",
    "ادولوس_ديتيكتور_تشيك": "adolos.detector.check",
    "ادولوس_ديتيكتور_ديتيكتور": "adolos.detector.Detector",
    "ادولوس_ديتيكتور_ديتيكتور_باج_إلى_نص": "adolos.detector.Detector.page_to_text",
    "ادولوس_ديتيكتور_ديتيكتور_تشيك": "adolos.detector.Detector.check",
    "ادولوس_ديتيكتور_ديتيكتور_سكور_نص": "adolos.detector.Detector.score_text",
    "ادولوس_ديتيكتور_ديتيكتور_ليفيل_فور": "adolos.detector.Detector.level_for",
    "ادولوس_ديتيكتور_ديتيكتور_ينكود": "adolos.detector.Detector.encode",
    "ادولوس_ديتيكتور_نتيجة": "adolos.detector.Result",
    "ادولوس_ديتيكتور_نتيجة_إلى_قاموس": "adolos.detector.Result.to_dict",
    "ادولوس_كلي_مين": "adolos.cli.main",
}

ADOLOS_CONSTS = {
    "ادولوس_باجينا_ا_تيكستو_MAX_TEXTO": "adolos.pagina_a_texto.MAX_TEXTO",
}

IMPORT_MODULES = ['adolos', 'adolos.cli', 'adolos.detector', 'adolos.pagina_a_texto']
IMPORT_CHECK = r"(?<![\w.])(?:adolos)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADOLOS_HELP = [
    "# adolos - مكتبة adolos للغة APL",
]

_ADOLOS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adolos_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADOLOS_CONSTS:
        return ADOLOS_CONSTS[word]
    if word in ADOLOS_FUNCS:
        return ADOLOS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADOLOS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADOLOS_TOKEN.sub(_adolos_replace, text)
