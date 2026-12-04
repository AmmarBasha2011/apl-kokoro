"""مولّد تلقائياً — مكتبة kokoro لـ APL.

مكتبة kokoro للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kokoro، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KOKORO_FUNCS = {
    "كوكورو_بيبيلين_K_بيبيلين": "kokoro.pipeline.KPipeline",
    "كوكورو_بيبيلين_K_بيبيلين_اربط_تيميستامبس": "kokoro.pipeline.KPipeline.join_timestamps",
    "كوكورو_بيبيلين_K_بيبيلين_توكينس_إلى_بس": "kokoro.pipeline.KPipeline.tokens_to_ps",
    "كوكورو_بيبيلين_K_بيبيلين_توكينس_إلى_نص": "kokoro.pipeline.KPipeline.tokens_to_text",
    "كوكورو_بيبيلين_K_بيبيلين_جينيرات_فروم_توكينس": "kokoro.pipeline.KPipeline.generate_from_tokens",
    "كوكورو_بيبيلين_K_بيبيلين_حمّل_سينجل_فويك": "kokoro.pipeline.KPipeline.load_single_voice",
    "كوكورو_بيبيلين_K_بيبيلين_حمّل_فويك": "kokoro.pipeline.KPipeline.load_voice",
    "كوكورو_بيبيلين_K_بيبيلين_واتيرفال_آخر": "kokoro.pipeline.KPipeline.waterfall_last",
    "كوكورو_بيبيلين_K_بيبيلين_ين_توكينيز": "kokoro.pipeline.KPipeline.en_tokenize",
    "كوكورو_بيبيلين_K_بيبيلين_ينفير": "kokoro.pipeline.KPipeline.infer",
    "كوكورو_كوستوم_ستفت_كوستوم_STFT": "kokoro.custom_stft.CustomSTFT",
    "كوكورو_كوستوم_ستفت_كوستوم_STFT_ترانسفورم": "kokoro.custom_stft.CustomSTFT.transform",
    "كوكورو_كوستوم_ستفت_كوستوم_STFT_فوروارد": "kokoro.custom_stft.CustomSTFT.forward",
    "كوكورو_كوستوم_ستفت_كوستوم_STFT_ينفيرس": "kokoro.custom_stft.CustomSTFT.inverse",
    "كوكورو_مودوليس_ادا_لير_نورم": "kokoro.modules.AdaLayerNorm",
    "كوكورو_مودوليس_ادا_لير_نورم_فوروارد": "kokoro.modules.AdaLayerNorm.forward",
    "كوكورو_مودوليس_بروسودي_بريديكتور": "kokoro.modules.ProsodyPredictor",
    "كوكورو_مودوليس_بروسودي_بريديكتور_F_0_نترين": "kokoro.modules.ProsodyPredictor.F0Ntrain",
    "كوكورو_مودوليس_بروسودي_بريديكتور_فوروارد": "kokoro.modules.ProsodyPredictor.forward",
    "كوكورو_مودوليس_دوراتيون_ينكودير": "kokoro.modules.DurationEncoder",
    "كوكورو_مودوليس_دوراتيون_ينكودير_فوروارد": "kokoro.modules.DurationEncoder.forward",
    "كوكورو_مودوليس_كوستوم_البيرت": "kokoro.modules.CustomAlbert",
    "كوكورو_مودوليس_كوستوم_البيرت_فوروارد": "kokoro.modules.CustomAlbert.forward",
    "كوكورو_مودوليس_لير_نورم": "kokoro.modules.LayerNorm",
    "كوكورو_مودوليس_لير_نورم_فوروارد": "kokoro.modules.LayerNorm.forward",
    "كوكورو_مودوليس_لينير_نورم": "kokoro.modules.LinearNorm",
    "كوكورو_مودوليس_لينير_نورم_فوروارد": "kokoro.modules.LinearNorm.forward",
    "كوكورو_مودوليس_نص_ينكودير": "kokoro.modules.TextEncoder",
    "كوكورو_مودوليس_نص_ينكودير_فوروارد": "kokoro.modules.TextEncoder.forward",
    "كوكورو_موديل_K_موديل": "kokoro.model.KModel",
    "كوكورو_موديل_K_موديل_فور_ONNX": "kokoro.model.KModelForONNX",
    "كوكورو_موديل_K_موديل_فور_ONNX_فوروارد": "kokoro.model.KModelForONNX.forward",
    "كوكورو_موديل_K_موديل_فوروارد": "kokoro.model.KModel.forward",
    "كوكورو_موديل_K_موديل_فوروارد_ويث_توكينس": "kokoro.model.KModel.forward_with_tokens",
    "كوكورو_يستفتنيت_ادا_IN_1_د": "kokoro.istftnet.AdaIN1d",
    "كوكورو_يستفتنيت_ادا_IN_1_د_فوروارد": "kokoro.istftnet.AdaIN1d.forward",
    "كوكورو_يستفتنيت_ادا_IN_ريس_بلوك_1": "kokoro.istftnet.AdaINResBlock1",
    "كوكورو_يستفتنيت_ادا_IN_ريس_بلوك_1_فوروارد": "kokoro.istftnet.AdaINResBlock1.forward",
    "كوكورو_يستفتنيت_ادين_ريس_بلك_1_د": "kokoro.istftnet.AdainResBlk1d",
    "كوكورو_يستفتنيت_ادين_ريس_بلك_1_د_فوروارد": "kokoro.istftnet.AdainResBlk1d.forward",
    "كوكورو_يستفتنيت_تورتش_STFT": "kokoro.istftnet.TorchSTFT",
    "كوكورو_يستفتنيت_تورتش_STFT_ترانسفورم": "kokoro.istftnet.TorchSTFT.transform",
    "كوكورو_يستفتنيت_تورتش_STFT_فوروارد": "kokoro.istftnet.TorchSTFT.forward",
    "كوكورو_يستفتنيت_تورتش_STFT_ينفيرس": "kokoro.istftnet.TorchSTFT.inverse",
    "كوكورو_يستفتنيت_جلب_بادينج": "kokoro.istftnet.get_padding",
    "كوكورو_يستفتنيت_جينيراتور": "kokoro.istftnet.Generator",
    "كوكورو_يستفتنيت_جينيراتور_فوروارد": "kokoro.istftnet.Generator.forward",
    "كوكورو_يستفتنيت_ديكودير": "kokoro.istftnet.Decoder",
    "كوكورو_يستفتنيت_ديكودير_فوروارد": "kokoro.istftnet.Decoder.forward",
    "كوكورو_يستفتنيت_ساورك_مودول_هن_NSF": "kokoro.istftnet.SourceModuleHnNSF",
    "كوكورو_يستفتنيت_ساورك_مودول_هن_NSF_فوروارد": "kokoro.istftnet.SourceModuleHnNSF.forward",
    "كوكورو_يستفتنيت_سين_جين": "kokoro.istftnet.SineGen",
    "كوكورو_يستفتنيت_سين_جين_فوروارد": "kokoro.istftnet.SineGen.forward",
    "كوكورو_يستفتنيت_وب_عينة_1_د": "kokoro.istftnet.UpSample1d",
    "كوكورو_يستفتنيت_وب_عينة_1_د_فوروارد": "kokoro.istftnet.UpSample1d.forward",
    "كوكورو_يستفتنيت_ينيت_ويغتس": "kokoro.istftnet.init_weights",
}

KOKORO_CONSTS = {
}

IMPORT_MODULES = ['kokoro', 'kokoro.custom_stft', 'kokoro.istftnet', 'kokoro.model', 'kokoro.modules', 'kokoro.pipeline']
IMPORT_CHECK = r"(?<![\w.])(?:kokoro)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KOKORO_HELP = [
    "# kokoro - مكتبة kokoro للغة APL",
]

_KOKORO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kokoro_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KOKORO_CONSTS:
        return KOKORO_CONSTS[word]
    if word in KOKORO_FUNCS:
        return KOKORO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KOKORO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KOKORO_TOKEN.sub(_kokoro_replace, text)
