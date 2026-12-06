# مكتبة pyevmasm للغة APL

مكتبة pyevmasm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyevmasm`.

## التثبيت

```
عمار مكتبة تحميل pyevmasm
```

أو من داخل مشروعك:

```apl
استورد pyevmasm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyevmasm`، فلازم تكون متسطبة:

```
pip install pyevmasm
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 18، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيفماسم_يفماسم_اسيمبل` | `pyevmasm.evmasm.assemble` | دالة |
| `بيفماسم_يفماسم_اسيمبل_خطأ` | `pyevmasm.evmasm.AssembleError` | دالة |
| `بيفماسم_يفماسم_اسيمبل_كل` | `pyevmasm.evmasm.assemble_all` | دالة |
| `بيفماسم_يفماسم_اسيمبل_هيكس` | `pyevmasm.evmasm.assemble_hex` | دالة |
| `بيفماسم_يفماسم_اسيمبل_واحد` | `pyevmasm.evmasm.assemble_one` | دالة |
| `بيفماسم_يفماسم_بارس_خطأ` | `pyevmasm.evmasm.ParseError` | دالة |
| `بيفماسم_يفماسم_بلوك_إلى_فورك` | `pyevmasm.evmasm.block_to_fork` | دالة |
| `بيفماسم_يفماسم_ديساسيمبل` | `pyevmasm.evmasm.disassemble` | دالة |
| `بيفماسم_يفماسم_ديساسيمبل_كل` | `pyevmasm.evmasm.disassemble_all` | دالة |
| `بيفماسم_يفماسم_ديساسيمبل_هيكس` | `pyevmasm.evmasm.disassemble_hex` | دالة |
| `بيفماسم_يفماسم_ديساسيمبل_واحد` | `pyevmasm.evmasm.disassemble_one` | دالة |
| `بيفماسم_يفماسم_ونكنون_منيمونيك_خطأ` | `pyevmasm.evmasm.UnknownMnemonicError` | دالة |
| `بيفماسم_يفماسم_ونكنون_وبكود_خطأ` | `pyevmasm.evmasm.UnknownOpcodeError` | دالة |
| `بيفماسم_يفماسم_ينستروكتيون` | `pyevmasm.evmasm.Instruction` | دالة |
| `بيفماسم_يفماسم_ينستروكتيون_بارس_وبيراند` | `pyevmasm.evmasm.Instruction.parse_operand` | دالة |
| `بيفماسم_يفماسم_ينستروكتيون_تابل` | `pyevmasm.evmasm.InstructionTable` | دالة |
| `بيفماسم_يفماسم_ينستروكتيون_تابل_جلب` | `pyevmasm.evmasm.InstructionTable.get` | دالة |
| `بيفماسم_يفماسم_ينستروكتيون_تابل_مفاتيح` | `pyevmasm.evmasm.InstructionTable.keys` | دالة |
| `بيفماسم_افتراضي_FORK` | `pyevmasm.DEFAULT_FORK` | ثابت |
| `بيفماسم_يفماسم_افتراضي_FORK` | `pyevmasm.evmasm.DEFAULT_FORK` | ثابت |
