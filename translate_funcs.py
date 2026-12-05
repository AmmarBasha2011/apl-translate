"""مولّد تلقائياً — مكتبة translate لـ APL.

مكتبة translate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية translate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRANSLATE_FUNCS = {
    "ترانسلات_بروفيديرس_أساس_أساس_بروفيدير": "translate.providers.base.BaseProvider",
    "ترانسلات_بروفيديرس_أساس_أساس_بروفيدير_جلب_ترجمة": "translate.providers.base.BaseProvider.get_translation",
    "ترانسلات_بروفيديرس_ديبل_ديبل_بروفيدير": "translate.providers.deepl.DeeplProvider",
    "ترانسلات_بروفيديرس_ديبل_ديبل_بروفيدير_جلب_ترجمة": "translate.providers.deepl.DeeplProvider.get_translation",
    "ترانسلات_بروفيديرس_ليبر_ليبر_بروفيدير": "translate.providers.libre.LibreProvider",
    "ترانسلات_بروفيديرس_ليبر_ليبر_بروفيدير_جلب_ترجمة": "translate.providers.libre.LibreProvider.get_translation",
    "ترانسلات_بروفيديرس_ميكروسوفت_ميكروسوفت_بروفيدير": "translate.providers.microsoft.MicrosoftProvider",
    "ترانسلات_بروفيديرس_ميكروسوفت_ميكروسوفت_بروفيدير_جلب_ترجمة": "translate.providers.microsoft.MicrosoftProvider.get_translation",
    "ترانسلات_بروفيديرس_ميميموري_ترانسلاتيد_مي_ميموري_بروفيدير": "translate.providers.mymemory_translated.MyMemoryProvider",
    "ترانسلات_بروفيديرس_ميميموري_ترانسلاتيد_مي_ميموري_بروفيدير_جلب_ترجمة": "translate.providers.mymemory_translated.MyMemoryProvider.get_translation",
    "ترانسلات_بروفيديرس_يانديكس_يانديكس_بروفيدير": "translate.providers.yandex.YandexProvider",
    "ترانسلات_بروفيديرس_يانديكس_يانديكس_بروفيدير_جلب_ترجمة": "translate.providers.yandex.YandexProvider.get_translation",
    "ترانسلات_ترانسلات_ترانسلاتور": "translate.translate.Translator",
    "ترانسلات_ترانسلات_ترانسلاتور_ترانسلات": "translate.translate.Translator.translate",
    "ترانسلات_مين_برينت_فيرسيون": "translate.main.print_version",
    "ترانسلات_مين_جلب_إعداد_معلومات": "translate.main.get_config_info",
    "ترانسلات_مين_جينيرات_إعداد": "translate.main.generate_config",
    "ترانسلات_يكسيبتيونس_ترجمة_خطأ": "translate.exceptions.TranslationError",
    "ترانسلات_يكسيبتيونس_ينفاليد_بروفيدير_خطأ": "translate.exceptions.InvalidProviderError",
}

TRANSLATE_CONSTS = {
    "ترانسلات_بروفيديرس_أساس_ترجمة_FROM_افتراضي": "translate.providers.base.TRANSLATION_FROM_DEFAULT",
    "ترانسلات_بروفيديرس_ديبل_ترجمة_FROM_افتراضي": "translate.providers.deepl.TRANSLATION_FROM_DEFAULT",
    "ترانسلات_بروفيديرس_ميكروسوفت_ترجمة_FROM_افتراضي": "translate.providers.microsoft.TRANSLATION_FROM_DEFAULT",
    "ترانسلات_بروفيديرس_يانديكس_ترجمة_FROM_افتراضي": "translate.providers.yandex.TRANSLATION_FROM_DEFAULT",
    "ترانسلات_ترانسلات_ترجمة_API_MAX_طول": "translate.translate.TRANSLATION_API_MAX_LENGTH",
    "ترانسلات_ترانسلات_ترجمة_FROM_افتراضي": "translate.translate.TRANSLATION_FROM_DEFAULT",
    "ترانسلات_كونستانتس_إعداد_FILE_PATH": "translate.constants.CONFIG_FILE_PATH",
    "ترانسلات_كونستانتس_افتراضي_بروفيدير": "translate.constants.DEFAULT_PROVIDER",
    "ترانسلات_كونستانتس_ترجمة_FROM_افتراضي": "translate.constants.TRANSLATION_FROM_DEFAULT",
    "ترانسلات_مين_إعداد_FILE_PATH": "translate.main.CONFIG_FILE_PATH",
    "ترانسلات_مين_افتراضي_بروفيدير": "translate.main.DEFAULT_PROVIDER",
    "ترانسلات_مين_ترجمة_FROM_افتراضي": "translate.main.TRANSLATION_FROM_DEFAULT",
}

IMPORT_MODULES = ['translate', 'translate.constants', 'translate.exceptions', 'translate.main', 'translate.providers.base', 'translate.providers.deepl', 'translate.providers.libre', 'translate.providers.microsoft', 'translate.providers.mymemory_translated', 'translate.providers.yandex', 'translate.translate']
IMPORT_CHECK = r"(?<![\w.])(?:translate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRANSLATE_HELP = [
    "# translate - مكتبة translate للغة APL",
]

_TRANSLATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _translate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRANSLATE_CONSTS:
        return TRANSLATE_CONSTS[word]
    if word in TRANSLATE_FUNCS:
        return TRANSLATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRANSLATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRANSLATE_TOKEN.sub(_translate_replace, text)
