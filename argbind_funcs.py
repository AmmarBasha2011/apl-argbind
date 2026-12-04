"""مولّد تلقائياً — مكتبة argbind لـ APL.

مكتبة argbind للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية argbind، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARGBIND_FUNCS = {
    "ارجبيند_ارجبيند_بارس_ارجس": "argbind.argbind.parse_args",
    "ارجبيند_ارجبيند_بويلد_بارسير": "argbind.argbind.build_parser",
    "ارجبيند_ارجبيند_بيند": "argbind.argbind.bind",
    "ارجبيند_ارجبيند_بيند_مودول": "argbind.argbind.bind_module",
    "ارجبيند_ارجبيند_جلب_وسيد_ارجس": "argbind.argbind.get_used_args",
    "ارجبيند_ارجبيند_حمّل_ارجس": "argbind.argbind.load_args",
    "ارجبيند_ارجبيند_سكوب": "argbind.argbind.scope",
    "ارجبيند_ارجبيند_فرّغ_ارجس": "argbind.argbind.dump_args",
    "ارجبيند_ارجبيند_نص_إلى_صف": "argbind.argbind.str_to_tuple",
    "ارجبيند_ارجبيند_نص_إلى_قائمة": "argbind.argbind.str_to_list",
    "ارجبيند_ارجبيند_نص_إلى_قاموس": "argbind.argbind.str_to_dict",
}

ARGBIND_CONSTS = {
    "ارجبيند_ارجبيند_DEBUG": "argbind.argbind.DEBUG",
    "ارجبيند_ارجبيند_HELP_WIDTH": "argbind.argbind.HELP_WIDTH",
}

IMPORT_MODULES = ['argbind', 'argbind.argbind']
IMPORT_CHECK = r"(?<![\w.])(?:argbind)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARGBIND_HELP = [
    "# argbind - مكتبة argbind للغة APL",
]

_ARGBIND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _argbind_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARGBIND_CONSTS:
        return ARGBIND_CONSTS[word]
    if word in ARGBIND_FUNCS:
        return ARGBIND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARGBIND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARGBIND_TOKEN.sub(_argbind_replace, text)
