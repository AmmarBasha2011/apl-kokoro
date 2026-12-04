# مكتبة kokoro للغة APL

مكتبة kokoro للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kokoro`.

## التثبيت

```
عمار مكتبة تحميل kokoro
```

أو من داخل مشروعك:

```apl
استورد kokoro
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kokoro`، فلازم تكون متسطبة:

```
pip install kokoro
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 56، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوكورو_بيبيلين_K_بيبيلين` | `kokoro.pipeline.KPipeline` | دالة |
| `كوكورو_بيبيلين_K_بيبيلين_اربط_تيميستامبس` | `kokoro.pipeline.KPipeline.join_timestamps` | دالة |
| `كوكورو_بيبيلين_K_بيبيلين_توكينس_إلى_بس` | `kokoro.pipeline.KPipeline.tokens_to_ps` | دالة |
| `كوكورو_بيبيلين_K_بيبيلين_توكينس_إلى_نص` | `kokoro.pipeline.KPipeline.tokens_to_text` | دالة |
| `كوكورو_بيبيلين_K_بيبيلين_جينيرات_فروم_توكينس` | `kokoro.pipeline.KPipeline.generate_from_tokens` | دالة |
| `كوكورو_بيبيلين_K_بيبيلين_حمّل_سينجل_فويك` | `kokoro.pipeline.KPipeline.load_single_voice` | دالة |
| `كوكورو_بيبيلين_K_بيبيلين_حمّل_فويك` | `kokoro.pipeline.KPipeline.load_voice` | دالة |
| `كوكورو_بيبيلين_K_بيبيلين_واتيرفال_آخر` | `kokoro.pipeline.KPipeline.waterfall_last` | دالة |
| `كوكورو_بيبيلين_K_بيبيلين_ين_توكينيز` | `kokoro.pipeline.KPipeline.en_tokenize` | دالة |
| `كوكورو_بيبيلين_K_بيبيلين_ينفير` | `kokoro.pipeline.KPipeline.infer` | دالة |
| `كوكورو_كوستوم_ستفت_كوستوم_STFT` | `kokoro.custom_stft.CustomSTFT` | دالة |
| `كوكورو_كوستوم_ستفت_كوستوم_STFT_ترانسفورم` | `kokoro.custom_stft.CustomSTFT.transform` | دالة |
| `كوكورو_كوستوم_ستفت_كوستوم_STFT_فوروارد` | `kokoro.custom_stft.CustomSTFT.forward` | دالة |
| `كوكورو_كوستوم_ستفت_كوستوم_STFT_ينفيرس` | `kokoro.custom_stft.CustomSTFT.inverse` | دالة |
| `كوكورو_مودوليس_ادا_لير_نورم` | `kokoro.modules.AdaLayerNorm` | دالة |
| `كوكورو_مودوليس_ادا_لير_نورم_فوروارد` | `kokoro.modules.AdaLayerNorm.forward` | دالة |
| `كوكورو_مودوليس_بروسودي_بريديكتور` | `kokoro.modules.ProsodyPredictor` | دالة |
| `كوكورو_مودوليس_بروسودي_بريديكتور_F_0_نترين` | `kokoro.modules.ProsodyPredictor.F0Ntrain` | دالة |
| `كوكورو_مودوليس_بروسودي_بريديكتور_فوروارد` | `kokoro.modules.ProsodyPredictor.forward` | دالة |
| `كوكورو_مودوليس_دوراتيون_ينكودير` | `kokoro.modules.DurationEncoder` | دالة |
| `كوكورو_مودوليس_دوراتيون_ينكودير_فوروارد` | `kokoro.modules.DurationEncoder.forward` | دالة |
| `كوكورو_مودوليس_كوستوم_البيرت` | `kokoro.modules.CustomAlbert` | دالة |
| `كوكورو_مودوليس_كوستوم_البيرت_فوروارد` | `kokoro.modules.CustomAlbert.forward` | دالة |
| `كوكورو_مودوليس_لير_نورم` | `kokoro.modules.LayerNorm` | دالة |
| `كوكورو_مودوليس_لير_نورم_فوروارد` | `kokoro.modules.LayerNorm.forward` | دالة |
| `كوكورو_مودوليس_لينير_نورم` | `kokoro.modules.LinearNorm` | دالة |
| `كوكورو_مودوليس_لينير_نورم_فوروارد` | `kokoro.modules.LinearNorm.forward` | دالة |
| `كوكورو_مودوليس_نص_ينكودير` | `kokoro.modules.TextEncoder` | دالة |
| `كوكورو_مودوليس_نص_ينكودير_فوروارد` | `kokoro.modules.TextEncoder.forward` | دالة |
| `كوكورو_موديل_K_موديل` | `kokoro.model.KModel` | دالة |
| `كوكورو_موديل_K_موديل_فور_ONNX` | `kokoro.model.KModelForONNX` | دالة |
| `كوكورو_موديل_K_موديل_فور_ONNX_فوروارد` | `kokoro.model.KModelForONNX.forward` | دالة |
| `كوكورو_موديل_K_موديل_فوروارد` | `kokoro.model.KModel.forward` | دالة |
| `كوكورو_موديل_K_موديل_فوروارد_ويث_توكينس` | `kokoro.model.KModel.forward_with_tokens` | دالة |
| `كوكورو_يستفتنيت_ادا_IN_1_د` | `kokoro.istftnet.AdaIN1d` | دالة |
| `كوكورو_يستفتنيت_ادا_IN_1_د_فوروارد` | `kokoro.istftnet.AdaIN1d.forward` | دالة |
| `كوكورو_يستفتنيت_ادا_IN_ريس_بلوك_1` | `kokoro.istftnet.AdaINResBlock1` | دالة |
| `كوكورو_يستفتنيت_ادا_IN_ريس_بلوك_1_فوروارد` | `kokoro.istftnet.AdaINResBlock1.forward` | دالة |
| `كوكورو_يستفتنيت_ادين_ريس_بلك_1_د` | `kokoro.istftnet.AdainResBlk1d` | دالة |
| `كوكورو_يستفتنيت_ادين_ريس_بلك_1_د_فوروارد` | `kokoro.istftnet.AdainResBlk1d.forward` | دالة |
| `كوكورو_يستفتنيت_تورتش_STFT` | `kokoro.istftnet.TorchSTFT` | دالة |
| `كوكورو_يستفتنيت_تورتش_STFT_ترانسفورم` | `kokoro.istftnet.TorchSTFT.transform` | دالة |
| `كوكورو_يستفتنيت_تورتش_STFT_فوروارد` | `kokoro.istftnet.TorchSTFT.forward` | دالة |
| `كوكورو_يستفتنيت_تورتش_STFT_ينفيرس` | `kokoro.istftnet.TorchSTFT.inverse` | دالة |
| `كوكورو_يستفتنيت_جلب_بادينج` | `kokoro.istftnet.get_padding` | دالة |
| `كوكورو_يستفتنيت_جينيراتور` | `kokoro.istftnet.Generator` | دالة |
| `كوكورو_يستفتنيت_جينيراتور_فوروارد` | `kokoro.istftnet.Generator.forward` | دالة |
| `كوكورو_يستفتنيت_ديكودير` | `kokoro.istftnet.Decoder` | دالة |
| `كوكورو_يستفتنيت_ديكودير_فوروارد` | `kokoro.istftnet.Decoder.forward` | دالة |
| `كوكورو_يستفتنيت_ساورك_مودول_هن_NSF` | `kokoro.istftnet.SourceModuleHnNSF` | دالة |
| `كوكورو_يستفتنيت_ساورك_مودول_هن_NSF_فوروارد` | `kokoro.istftnet.SourceModuleHnNSF.forward` | دالة |
| `كوكورو_يستفتنيت_سين_جين` | `kokoro.istftnet.SineGen` | دالة |
| `كوكورو_يستفتنيت_سين_جين_فوروارد` | `kokoro.istftnet.SineGen.forward` | دالة |
| `كوكورو_يستفتنيت_وب_عينة_1_د` | `kokoro.istftnet.UpSample1d` | دالة |
| `كوكورو_يستفتنيت_وب_عينة_1_د_فوروارد` | `kokoro.istftnet.UpSample1d.forward` | دالة |
| `كوكورو_يستفتنيت_ينيت_ويغتس` | `kokoro.istftnet.init_weights` | دالة |
