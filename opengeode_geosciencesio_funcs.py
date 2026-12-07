"""مولّد تلقائياً — مكتبة opengeode_geosciencesio لـ APL.

مكتبة opengeode_geosciencesio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opengeode_geosciencesio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENGEODE_GEOSCIENCESIO_FUNCS = {
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_موديل_B_ريب_جيوس_يكسبورتير": "opengeode_geosciencesio.opengeode_geosciencesio_py_model.BRepGeosExporter",
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_موديل_B_ريب_جيوس_يكسبورتير_أضف_ويل_بيرفوراتيونس": "opengeode_geosciencesio.opengeode_geosciencesio_py_model.BRepGeosExporter.add_well_perforations",
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_موديل_B_ريب_جيوس_يكسبورتير_شغّل": "opengeode_geosciencesio.opengeode_geosciencesio_py_model.BRepGeosExporter.run",
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_موديل_B_ريب_جيوس_يكسبورتير_ضبط_فيسيكال_بروبليم": "opengeode_geosciencesio.opengeode_geosciencesio_py_model.BRepGeosExporter.set_physical_problem",
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_موديل_افتح_جيود_جيوسينسيس_IO_موديل_ليبراري": "opengeode_geosciencesio.opengeode_geosciencesio_py_model.OpenGeodeGeosciencesIOModelLibrary",
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_موديل_افتح_جيود_جيوسينسيس_IO_موديل_ليبراري_ينيتياليز": "opengeode_geosciencesio.opengeode_geosciencesio_py_model.OpenGeodeGeosciencesIOModelLibrary.initialize",
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_موديل_ستروكتورال_موديل_جيوس_يكسبورتير": "opengeode_geosciencesio.opengeode_geosciencesio_py_model.StructuralModelGeosExporter",
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_موديل_ستروكتورال_موديل_جيوس_يكسبورتير_أضف_ويل_بيرفوراتيونس": "opengeode_geosciencesio.opengeode_geosciencesio_py_model.StructuralModelGeosExporter.add_well_perforations",
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_موديل_ستروكتورال_موديل_جيوس_يكسبورتير_شغّل": "opengeode_geosciencesio.opengeode_geosciencesio_py_model.StructuralModelGeosExporter.run",
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_موديل_ستروكتورال_موديل_جيوس_يكسبورتير_ضبط_فيسيكال_بروبليم": "opengeode_geosciencesio.opengeode_geosciencesio_py_model.StructuralModelGeosExporter.set_physical_problem",
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_ميش_افتح_جيود_جيوسينسيس_IO_ميش_ليبراري": "opengeode_geosciencesio.opengeode_geosciencesio_py_mesh.OpenGeodeGeosciencesIOMeshLibrary",
    "وبينجيود_جيوسينسيسيو_وبينجيود_جيوسينسيسيو_بي_ميش_افتح_جيود_جيوسينسيس_IO_ميش_ليبراري_ينيتياليز": "opengeode_geosciencesio.opengeode_geosciencesio_py_mesh.OpenGeodeGeosciencesIOMeshLibrary.initialize",
}

OPENGEODE_GEOSCIENCESIO_CONSTS = {
}

IMPORT_MODULES = ['opengeode_geosciencesio', 'opengeode_geosciencesio.opengeode_geosciencesio_py_mesh', 'opengeode_geosciencesio.opengeode_geosciencesio_py_model']
IMPORT_CHECK = r"(?<![\w.])(?:opengeode_geosciencesio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENGEODE_GEOSCIENCESIO_HELP = [
    "# opengeode_geosciencesio - مكتبة opengeode_geosciencesio للغة APL",
]

_OPENGEODE_GEOSCIENCESIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opengeode_geosciencesio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENGEODE_GEOSCIENCESIO_CONSTS:
        return OPENGEODE_GEOSCIENCESIO_CONSTS[word]
    if word in OPENGEODE_GEOSCIENCESIO_FUNCS:
        return OPENGEODE_GEOSCIENCESIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENGEODE_GEOSCIENCESIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENGEODE_GEOSCIENCESIO_TOKEN.sub(_opengeode_geosciencesio_replace, text)
