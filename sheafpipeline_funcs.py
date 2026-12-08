"""مولّد تلقائياً — مكتبة sheafpipeline لـ APL.

مكتبة sheafpipeline للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sheafpipeline، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHEAFPIPELINE_FUNCS = {
    "شيفبيبيلين_بيبيلين_بيبيلين_ستاج": "sheafpipeline.pipeline.PipelineStage",
    "شيفبيبيلين_بيبيلين_ريدي_ستاجيس": "sheafpipeline.pipeline.ready_stages",
    "شيفبيبيلين_بيبيلين_فاليدات_ستاجيس": "sheafpipeline.pipeline.validate_stages",
    "شيفبيبيلين_بيبيلين_يكسيكوتيون_بلان": "sheafpipeline.pipeline.execution_plan",
    "شيفبيبيلين_معلومات_بروجيكت_معلومات": "sheafpipeline.info.project_info",
}

SHEAFPIPELINE_CONSTS = {
}

IMPORT_MODULES = ['sheafpipeline', 'sheafpipeline.info', 'sheafpipeline.pipeline']
IMPORT_CHECK = r"(?<![\w.])(?:sheafpipeline)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHEAFPIPELINE_HELP = [
    "# sheafpipeline - مكتبة sheafpipeline للغة APL",
]

_SHEAFPIPELINE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sheafpipeline_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHEAFPIPELINE_CONSTS:
        return SHEAFPIPELINE_CONSTS[word]
    if word in SHEAFPIPELINE_FUNCS:
        return SHEAFPIPELINE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHEAFPIPELINE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHEAFPIPELINE_TOKEN.sub(_sheafpipeline_replace, text)
