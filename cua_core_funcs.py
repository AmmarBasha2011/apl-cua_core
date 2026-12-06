"""مولّد تلقائياً — مكتبة cua_core لـ APL.

مكتبة cua_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cua_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUA_CORE_FUNCS = {
    "كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت": "cua_core.telemetry.posthog.PostHogTelemetryClient",
    "كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت_جلب_كلينت": "cua_core.telemetry.posthog.PostHogTelemetryClient.get_client",
    "كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت_ديستروي_كلينت": "cua_core.telemetry.posthog.PostHogTelemetryClient.destroy_client",
    "كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت_ريكورد_يفينت": "cua_core.telemetry.posthog.PostHogTelemetryClient.record_event",
    "كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت_فلوش": "cua_core.telemetry.posthog.PostHogTelemetryClient.flush",
    "كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت_هل_تيليميتري_ينابليد": "cua_core.telemetry.posthog.PostHogTelemetryClient.is_telemetry_enabled",
    "كوا_كور_تيليميتري_بوسثوج_ديستروي_تيليميتري_كلينت": "cua_core.telemetry.posthog.destroy_telemetry_client",
    "كوا_كور_تيليميتري_بوسثوج_ريكورد_يفينت": "cua_core.telemetry.posthog.record_event",
    "كوا_كور_تيليميتري_بوسثوج_هل_تيليميتري_ينابليد": "cua_core.telemetry.posthog.is_telemetry_enabled",
    "كوا_كور_تيليميتري_وتيل_إنشاء_سبان": "cua_core.telemetry.otel.create_span",
    "كوا_كور_تيليميتري_وتيل_تراك_كونكورينت": "cua_core.telemetry.otel.track_concurrent",
    "كوا_كور_تيليميتري_وتيل_ريكورد_توكينس": "cua_core.telemetry.otel.record_tokens",
    "كوا_كور_تيليميتري_وتيل_ريكورد_خطأ": "cua_core.telemetry.otel.record_error",
    "كوا_كور_تيليميتري_وتيل_ريكورد_وبيراتيون": "cua_core.telemetry.otel.record_operation",
    "كوا_كور_تيليميتري_وتيل_هل_وتيل_ينابليد": "cua_core.telemetry.otel.is_otel_enabled",
    "كوا_كور_تيليميتري_وتيل_ينسترومينت_اسينك": "cua_core.telemetry.otel.instrument_async",
    "كوا_كور_تيليميتري_وتيل_ينسترومينت_تزامن": "cua_core.telemetry.otel.instrument_sync",
    "كوا_كور_هتب_كوا_فيرسيون_هيديرس": "cua_core.http.cua_version_headers",
}

CUA_CORE_CONSTS = {
    "كوا_كور_CUA_كلينت_فيرسيون_هيدير": "cua_core.CUA_CLIENT_VERSION_HEADER",
    "كوا_كور_تيليميتري_بوسثوج_بوبليك_بوسثوج_API_KEY": "cua_core.telemetry.posthog.PUBLIC_POSTHOG_API_KEY",
    "كوا_كور_تيليميتري_بوسثوج_بوبليك_بوسثوج_HOST": "cua_core.telemetry.posthog.PUBLIC_POSTHOG_HOST",
    "كوا_كور_تيليميتري_وتيل_افتراضي_OTEL_يندبوينت": "cua_core.telemetry.otel.DEFAULT_OTEL_ENDPOINT",
    "كوا_كور_هتب_CUA_كلينت_فيرسيون_هيدير": "cua_core.http.CUA_CLIENT_VERSION_HEADER",
}

IMPORT_MODULES = ['cua_core', 'cua_core.http', 'cua_core.telemetry.otel', 'cua_core.telemetry.posthog']
IMPORT_CHECK = r"(?<![\w.])(?:cua_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUA_CORE_HELP = [
    "# cua_core - مكتبة cua_core للغة APL",
]

_CUA_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cua_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CUA_CORE_CONSTS:
        return CUA_CORE_CONSTS[word]
    if word in CUA_CORE_FUNCS:
        return CUA_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CUA_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CUA_CORE_TOKEN.sub(_cua_core_replace, text)
