Last updated: 2026-12-05

# مكتبة translate للغة APL

مكتبة translate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `translate`.

## التثبيت

```
عمار مكتبة تحميل translate
```

أو من داخل مشروعك:

```apl
استورد translate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `translate`، فلازم تكون متسطبة:

```
pip install translate
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 19، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ترانسلات_بروفيديرس_أساس_أساس_بروفيدير` | `translate.providers.base.BaseProvider` | دالة |
| `ترانسلات_بروفيديرس_أساس_أساس_بروفيدير_جلب_ترجمة` | `translate.providers.base.BaseProvider.get_translation` | دالة |
| `ترانسلات_بروفيديرس_ديبل_ديبل_بروفيدير` | `translate.providers.deepl.DeeplProvider` | دالة |
| `ترانسلات_بروفيديرس_ديبل_ديبل_بروفيدير_جلب_ترجمة` | `translate.providers.deepl.DeeplProvider.get_translation` | دالة |
| `ترانسلات_بروفيديرس_ليبر_ليبر_بروفيدير` | `translate.providers.libre.LibreProvider` | دالة |
| `ترانسلات_بروفيديرس_ليبر_ليبر_بروفيدير_جلب_ترجمة` | `translate.providers.libre.LibreProvider.get_translation` | دالة |
| `ترانسلات_بروفيديرس_ميكروسوفت_ميكروسوفت_بروفيدير` | `translate.providers.microsoft.MicrosoftProvider` | دالة |
| `ترانسلات_بروفيديرس_ميكروسوفت_ميكروسوفت_بروفيدير_جلب_ترجمة` | `translate.providers.microsoft.MicrosoftProvider.get_translation` | دالة |
| `ترانسلات_بروفيديرس_ميميموري_ترانسلاتيد_مي_ميموري_بروفيدير` | `translate.providers.mymemory_translated.MyMemoryProvider` | دالة |
| `ترانسلات_بروفيديرس_ميميموري_ترانسلاتيد_مي_ميموري_بروفيدير_جلب_ترجمة` | `translate.providers.mymemory_translated.MyMemoryProvider.get_translation` | دالة |
| `ترانسلات_بروفيديرس_يانديكس_يانديكس_بروفيدير` | `translate.providers.yandex.YandexProvider` | دالة |
| `ترانسلات_بروفيديرس_يانديكس_يانديكس_بروفيدير_جلب_ترجمة` | `translate.providers.yandex.YandexProvider.get_translation` | دالة |
| `ترانسلات_ترانسلات_ترانسلاتور` | `translate.translate.Translator` | دالة |
| `ترانسلات_ترانسلات_ترانسلاتور_ترانسلات` | `translate.translate.Translator.translate` | دالة |
| `ترانسلات_مين_برينت_فيرسيون` | `translate.main.print_version` | دالة |
| `ترانسلات_مين_جلب_إعداد_معلومات` | `translate.main.get_config_info` | دالة |
| `ترانسلات_مين_جينيرات_إعداد` | `translate.main.generate_config` | دالة |
| `ترانسلات_يكسيبتيونس_ترجمة_خطأ` | `translate.exceptions.TranslationError` | دالة |
| `ترانسلات_يكسيبتيونس_ينفاليد_بروفيدير_خطأ` | `translate.exceptions.InvalidProviderError` | دالة |
| `ترانسلات_بروفيديرس_أساس_ترجمة_FROM_افتراضي` | `translate.providers.base.TRANSLATION_FROM_DEFAULT` | ثابت |
| `ترانسلات_بروفيديرس_ديبل_ترجمة_FROM_افتراضي` | `translate.providers.deepl.TRANSLATION_FROM_DEFAULT` | ثابت |
| `ترانسلات_بروفيديرس_ميكروسوفت_ترجمة_FROM_افتراضي` | `translate.providers.microsoft.TRANSLATION_FROM_DEFAULT` | ثابت |
| `ترانسلات_بروفيديرس_يانديكس_ترجمة_FROM_افتراضي` | `translate.providers.yandex.TRANSLATION_FROM_DEFAULT` | ثابت |
| `ترانسلات_ترانسلات_ترجمة_API_MAX_طول` | `translate.translate.TRANSLATION_API_MAX_LENGTH` | ثابت |
| `ترانسلات_ترانسلات_ترجمة_FROM_افتراضي` | `translate.translate.TRANSLATION_FROM_DEFAULT` | ثابت |
| `ترانسلات_كونستانتس_إعداد_FILE_PATH` | `translate.constants.CONFIG_FILE_PATH` | ثابت |
| `ترانسلات_كونستانتس_افتراضي_بروفيدير` | `translate.constants.DEFAULT_PROVIDER` | ثابت |
| `ترانسلات_كونستانتس_ترجمة_FROM_افتراضي` | `translate.constants.TRANSLATION_FROM_DEFAULT` | ثابت |
| `ترانسلات_مين_إعداد_FILE_PATH` | `translate.main.CONFIG_FILE_PATH` | ثابت |
| `ترانسلات_مين_افتراضي_بروفيدير` | `translate.main.DEFAULT_PROVIDER` | ثابت |
| `ترانسلات_مين_ترجمة_FROM_افتراضي` | `translate.main.TRANSLATION_FROM_DEFAULT` | ثابت |
