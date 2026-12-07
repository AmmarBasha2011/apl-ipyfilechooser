"""مولّد تلقائياً — مكتبة ipyfilechooser لـ APL.

مكتبة ipyfilechooser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipyfilechooser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYFILECHOOSER_FUNCS = {
    "يبيفيليتشوسير_فيليتشوسير_ملف_تشوسير": "ipyfilechooser.filechooser.FileChooser",
    "يبيفيليتشوسير_فيليتشوسير_ملف_تشوسير_جلب_ينتيراكت_قيمة": "ipyfilechooser.filechooser.FileChooser.get_interact_value",
    "يبيفيليتشوسير_فيليتشوسير_ملف_تشوسير_ريجيستير_رد_نداء": "ipyfilechooser.filechooser.FileChooser.register_callback",
    "يبيفيليتشوسير_فيليتشوسير_ملف_تشوسير_ريسيت": "ipyfilechooser.filechooser.FileChooser.reset",
    "يبيفيليتشوسير_فيليتشوسير_ملف_تشوسير_ريفريش": "ipyfilechooser.filechooser.FileChooser.refresh",
    "يبيفيليتشوسير_وتيلس_بريبيند_دير_يكونس": "ipyfilechooser.utils.prepend_dir_icons",
    "يبيفيليتشوسير_وتيلس_جلب_دريف_ليتيرس": "ipyfilechooser.utils.get_drive_letters",
    "يبيفيليتشوسير_وتيلس_جلب_دير_كونتينتس": "ipyfilechooser.utils.get_dir_contents",
    "يبيفيليتشوسير_وتيلس_جلب_سوباثس": "ipyfilechooser.utils.get_subpaths",
    "يبيفيليتشوسير_وتيلس_ستريب_بارينت_مسار": "ipyfilechooser.utils.strip_parent_path",
    "يبيفيليتشوسير_وتيلس_طابق_عنصر": "ipyfilechooser.utils.match_item",
    "يبيفيليتشوسير_وتيلس_نورماليز_مسار": "ipyfilechooser.utils.normalize_path",
    "يبيفيليتشوسير_وتيلس_هل_فاليد_فيلينام": "ipyfilechooser.utils.is_valid_filename",
    "يبيفيليتشوسير_وتيلس_يملك_بارينت": "ipyfilechooser.utils.has_parent",
    "يبيفيليتشوسير_وتيلس_يملك_بارينت_مسار": "ipyfilechooser.utils.has_parent_path",
    "يبيفيليتشوسير_يرورس_بارينت_مسار_خطأ": "ipyfilechooser.errors.ParentPathError",
    "يبيفيليتشوسير_يرورس_ينفاليد_مسار_خطأ": "ipyfilechooser.errors.InvalidPathError",
    "يبيفيليتشوسير_يرورس_ينفاليد_ملف_اسم_خطأ": "ipyfilechooser.errors.InvalidFileNameError",
}

IPYFILECHOOSER_CONSTS = {
}

IMPORT_MODULES = ['ipyfilechooser', 'ipyfilechooser.errors', 'ipyfilechooser.filechooser', 'ipyfilechooser.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ipyfilechooser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYFILECHOOSER_HELP = [
    "# ipyfilechooser - مكتبة ipyfilechooser للغة APL",
]

_IPYFILECHOOSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipyfilechooser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYFILECHOOSER_CONSTS:
        return IPYFILECHOOSER_CONSTS[word]
    if word in IPYFILECHOOSER_FUNCS:
        return IPYFILECHOOSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYFILECHOOSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYFILECHOOSER_TOKEN.sub(_ipyfilechooser_replace, text)
