"""مولّد تلقائياً — مكتبة cn2an لـ APL.

مكتبة cn2an للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cn2an، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CN2AN_FUNCS = {
    "كن_2_ان_ان_2_كن_تيست_ان_2_كن_تيست": "cn2an.an2cn_test.An2CnTest",
    "كن_2_ان_ان_2_كن_تيست_ان_2_كن_تيست_تيست_ان_2_كن": "cn2an.an2cn_test.An2CnTest.test_an2cn",
    "كن_2_ان_ان_2_كن_تيست_ان_2_كن_تيست_ضبط_وب": "cn2an.an2cn_test.An2CnTest.setUp",
    "كن_2_ان_ترانسفورم_تيست_ترانسفورم_تيست": "cn2an.transform_test.TransformTest",
    "كن_2_ان_ترانسفورم_تيست_ترانسفورم_تيست_تيست_ترانسفورم": "cn2an.transform_test.TransformTest.test_transform",
    "كن_2_ان_ترانسفورم_تيست_ترانسفورم_تيست_ضبط_وب": "cn2an.transform_test.TransformTest.setUp",
    "كن_2_ان_كن_2_ان_تيست_كن_2_ان_تيست": "cn2an.cn2an_test.Cn2anTest",
    "كن_2_ان_كن_2_ان_تيست_كن_2_ان_تيست_تيست_كن_2_ان": "cn2an.cn2an_test.Cn2anTest.test_cn2an",
    "كن_2_ان_كن_2_ان_تيست_كن_2_ان_تيست_ضبط_وب": "cn2an.cn2an_test.Cn2anTest.setUp",
}

CN2AN_CONSTS = {
}

IMPORT_MODULES = ['cn2an', 'cn2an.an2cn', 'cn2an.an2cn_test', 'cn2an.cn2an', 'cn2an.cn2an_test', 'cn2an.transform', 'cn2an.transform_test']
IMPORT_CHECK = r"(?<![\w.])(?:cn2an)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CN2AN_HELP = [
    "# cn2an - مكتبة cn2an للغة APL",
]

_CN2AN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cn2an_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CN2AN_CONSTS:
        return CN2AN_CONSTS[word]
    if word in CN2AN_FUNCS:
        return CN2AN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CN2AN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CN2AN_TOKEN.sub(_cn2an_replace, text)
