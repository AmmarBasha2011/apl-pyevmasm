"""مولّد تلقائياً — مكتبة pyevmasm لـ APL.

مكتبة pyevmasm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyevmasm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYEVMASM_FUNCS = {
    "بيفماسم_يفماسم_اسيمبل": "pyevmasm.evmasm.assemble",
    "بيفماسم_يفماسم_اسيمبل_خطأ": "pyevmasm.evmasm.AssembleError",
    "بيفماسم_يفماسم_اسيمبل_كل": "pyevmasm.evmasm.assemble_all",
    "بيفماسم_يفماسم_اسيمبل_هيكس": "pyevmasm.evmasm.assemble_hex",
    "بيفماسم_يفماسم_اسيمبل_واحد": "pyevmasm.evmasm.assemble_one",
    "بيفماسم_يفماسم_بارس_خطأ": "pyevmasm.evmasm.ParseError",
    "بيفماسم_يفماسم_بلوك_إلى_فورك": "pyevmasm.evmasm.block_to_fork",
    "بيفماسم_يفماسم_ديساسيمبل": "pyevmasm.evmasm.disassemble",
    "بيفماسم_يفماسم_ديساسيمبل_كل": "pyevmasm.evmasm.disassemble_all",
    "بيفماسم_يفماسم_ديساسيمبل_هيكس": "pyevmasm.evmasm.disassemble_hex",
    "بيفماسم_يفماسم_ديساسيمبل_واحد": "pyevmasm.evmasm.disassemble_one",
    "بيفماسم_يفماسم_ونكنون_منيمونيك_خطأ": "pyevmasm.evmasm.UnknownMnemonicError",
    "بيفماسم_يفماسم_ونكنون_وبكود_خطأ": "pyevmasm.evmasm.UnknownOpcodeError",
    "بيفماسم_يفماسم_ينستروكتيون": "pyevmasm.evmasm.Instruction",
    "بيفماسم_يفماسم_ينستروكتيون_بارس_وبيراند": "pyevmasm.evmasm.Instruction.parse_operand",
    "بيفماسم_يفماسم_ينستروكتيون_تابل": "pyevmasm.evmasm.InstructionTable",
    "بيفماسم_يفماسم_ينستروكتيون_تابل_جلب": "pyevmasm.evmasm.InstructionTable.get",
    "بيفماسم_يفماسم_ينستروكتيون_تابل_مفاتيح": "pyevmasm.evmasm.InstructionTable.keys",
}

PYEVMASM_CONSTS = {
    "بيفماسم_افتراضي_FORK": "pyevmasm.DEFAULT_FORK",
    "بيفماسم_يفماسم_افتراضي_FORK": "pyevmasm.evmasm.DEFAULT_FORK",
}

IMPORT_MODULES = ['pyevmasm', 'pyevmasm.evmasm']
IMPORT_CHECK = r"(?<![\w.])(?:pyevmasm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYEVMASM_HELP = [
    "# pyevmasm - مكتبة pyevmasm للغة APL",
]

_PYEVMASM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyevmasm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYEVMASM_CONSTS:
        return PYEVMASM_CONSTS[word]
    if word in PYEVMASM_FUNCS:
        return PYEVMASM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYEVMASM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYEVMASM_TOKEN.sub(_pyevmasm_replace, text)
