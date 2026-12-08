"""مولّد تلقائياً — مكتبة matplotlib_extensions لـ APL.

مكتبة matplotlib_extensions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mplextensions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MATPLOTLIB_EXTENSIONS_FUNCS = {
    "مبليكستينسيونس_بلوتينج_فونكتيونس_مولتي_يمشو": "mplextensions.plotting_functions.multi_imshow",
    "مبليكستينسيونس_بلوتينج_فونكتيونس_مولتيكولور_بلوت": "mplextensions.plotting_functions.multicolor_plot",
    "مبليكستينسيونس_بلوتينج_فونكتيونس_وقت_بلوت": "mplextensions.plotting_functions.time_plot",
    "مبليكستينسيونس_بلوتينج_فونكتيونس_وقت_سكاتير": "mplextensions.plotting_functions.time_scatter",
    "مبليكستينسيونس_بلوتينج_فونكتيونس_وقت_يمشو": "mplextensions.plotting_functions.time_imshow",
    "مبليكستينسيونس_وتيلس_ضبط_حجم": "mplextensions.utils.set_size",
}

MATPLOTLIB_EXTENSIONS_CONSTS = {
}

IMPORT_MODULES = ['mplextensions', 'mplextensions.plotting_functions', 'mplextensions.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mplextensions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MATPLOTLIB_EXTENSIONS_HELP = [
    "# matplotlib_extensions - مكتبة matplotlib_extensions للغة APL",
]

_MATPLOTLIB_EXTENSIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _matplotlib_extensions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MATPLOTLIB_EXTENSIONS_CONSTS:
        return MATPLOTLIB_EXTENSIONS_CONSTS[word]
    if word in MATPLOTLIB_EXTENSIONS_FUNCS:
        return MATPLOTLIB_EXTENSIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MATPLOTLIB_EXTENSIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MATPLOTLIB_EXTENSIONS_TOKEN.sub(_matplotlib_extensions_replace, text)
