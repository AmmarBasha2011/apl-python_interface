"""مولّد تلقائياً — مكتبة python_interface لـ APL.

مكتبة interface للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية interface، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_INTERFACE_FUNCS = {
    "ينتيرفاك_تيبيتشيك_انوتاتيونس_كومباتيبل": "interface.typecheck.annotations_compatible",
    "ينتيرفاك_تيبيتشيك_بارامس_كومباتيبل": "interface.typecheck.params_compatible",
    "ينتيرفاك_تيبيتشيك_بوسيتيونالس_كومباتيبل": "interface.typecheck.positionals_compatible",
    "ينتيرفاك_تيبيتشيك_كومباتيبل": "interface.typecheck.compatible",
    "ينتيرفاك_تيبيتشيك_كيوردس_كومباتيبل": "interface.typecheck.keywords_compatible",
    "ينتيرفاك_تيبيتشيك_هل_بوسيتيونال": "interface.typecheck.is_positional",
    "ينتيرفاك_تيبيتشيك_يملك_افتراضي": "interface.typecheck.has_default",
    "ينتيرفاك_تيبيد_سيجناتور_تيبيد_سيجناتور": "interface.typed_signature.TypedSignature",
    "ينتيرفاك_تيبيد_سيجناتور_يكستراكت_فونك": "interface.typed_signature.extract_func",
    "ينتيرفاك_فورماتينج_بوليتيد_قائمة": "interface.formatting.bulleted_list",
    "ينتيرفاك_فونكتيونال_دزيب": "interface.functional.dzip",
    "ينتيرفاك_فونكتيونال_فالفيلتير": "interface.functional.valfilter",
    "ينتيرفاك_فونكتيونال_كومبليمينت": "interface.functional.complement",
    "ينتيرفاك_فونكتيونال_كيسورتيد": "interface.functional.keysorted",
    "ينتيرفاك_فونكتيونال_كيفيلتير": "interface.functional.keyfilter",
    "ينتيرفاك_فونكتيونال_منزلق_نافذة": "interface.functional.sliding_window",
    "ينتيرفاك_كومبات_اضمم_الأطول": "interface.compat.zip_longest",
    "ينتيرفاك_كومبات_ريس_فروم": "interface.compat.raise_from",
    "ينتيرفاك_كومبات_فيوكيس": "interface.compat.viewkeys",
    "ينتيرفاك_كومبات_ويث_ميتاكلاس": "interface.compat.with_metaclass",
    "ينتيرفاك_وتيلس_فريد": "interface.utils.unique",
    "ينتيرفاك_وتيلس_هل_ا": "interface.utils.is_a",
    "ينتيرفاك_ينتيرفاك_ستاتيك_جلب_نوع_اتر": "interface.interface.static_get_type_attr",
    "ينتيرفاك_ينتيرفاك_فورمات_يفاك_ميثود_دوكس": "interface.interface.format_iface_method_docs",
    "ينتيرفاك_ينتيرفاك_يمبليمينتس_ميتا": "interface.interface.ImplementsMeta",
    "ينتيرفاك_ينتيرفاك_يمبليمينتس_ميتا_ينتيرفاسيس": "interface.interface.ImplementsMeta.interfaces",
    "ينتيرفاك_ينتيرفاك_ينتيرفاك": "interface.interface.Interface",
    "ينتيرفاك_ينتيرفاك_ينتيرفاك_ميتا": "interface.interface.InterfaceMeta",
    "ينتيرفاك_ينتيرفاك_ينتيرفاك_ميتا_فيريفي": "interface.interface.InterfaceMeta.verify",
    "ينتيرفاك_ينتيرفاك_ينفاليد_يمبليمينتاتيون": "interface.interface.InvalidImplementation",
}

PYTHON_INTERFACE_CONSTS = {
    "ينتيرفاك_كومبات_PY2": "interface.compat.PY2",
    "ينتيرفاك_كومبات_PY3": "interface.compat.PY3",
}

IMPORT_MODULES = ['interface', 'interface.compat', 'interface.default', 'interface.formatting', 'interface.functional', 'interface.interface', 'interface.typecheck', 'interface.typed_signature', 'interface.utils']
IMPORT_CHECK = r"(?<![\w.])(?:interface)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_INTERFACE_HELP = [
    "# python_interface - مكتبة interface للغة APL",
]

_PYTHON_INTERFACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_interface_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_INTERFACE_CONSTS:
        return PYTHON_INTERFACE_CONSTS[word]
    if word in PYTHON_INTERFACE_FUNCS:
        return PYTHON_INTERFACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_INTERFACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_INTERFACE_TOKEN.sub(_python_interface_replace, text)
