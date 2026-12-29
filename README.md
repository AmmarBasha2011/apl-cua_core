Last updated: 2026-12-06

# مكتبة cua_core للغة APL

مكتبة cua_core للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cua_core`.

## التثبيت

```
عمار مكتبة تحميل cua_core
```

أو من داخل مشروعك:

```apl
استورد cua_core
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cua_core`، فلازم تكون متسطبة:

```
pip install cua-core
```

## الكلمات اللي بتضيفها

**23 عنصراً عربياً** (الدوال: 18، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت` | `cua_core.telemetry.posthog.PostHogTelemetryClient` | دالة |
| `كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت_جلب_كلينت` | `cua_core.telemetry.posthog.PostHogTelemetryClient.get_client` | دالة |
| `كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت_ديستروي_كلينت` | `cua_core.telemetry.posthog.PostHogTelemetryClient.destroy_client` | دالة |
| `كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت_ريكورد_يفينت` | `cua_core.telemetry.posthog.PostHogTelemetryClient.record_event` | دالة |
| `كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت_فلوش` | `cua_core.telemetry.posthog.PostHogTelemetryClient.flush` | دالة |
| `كوا_كور_تيليميتري_بوسثوج_بوست_هوج_تيليميتري_كلينت_هل_تيليميتري_ينابليد` | `cua_core.telemetry.posthog.PostHogTelemetryClient.is_telemetry_enabled` | دالة |
| `كوا_كور_تيليميتري_بوسثوج_ديستروي_تيليميتري_كلينت` | `cua_core.telemetry.posthog.destroy_telemetry_client` | دالة |
| `كوا_كور_تيليميتري_بوسثوج_ريكورد_يفينت` | `cua_core.telemetry.posthog.record_event` | دالة |
| `كوا_كور_تيليميتري_بوسثوج_هل_تيليميتري_ينابليد` | `cua_core.telemetry.posthog.is_telemetry_enabled` | دالة |
| `كوا_كور_تيليميتري_وتيل_إنشاء_سبان` | `cua_core.telemetry.otel.create_span` | دالة |
| `كوا_كور_تيليميتري_وتيل_تراك_كونكورينت` | `cua_core.telemetry.otel.track_concurrent` | دالة |
| `كوا_كور_تيليميتري_وتيل_ريكورد_توكينس` | `cua_core.telemetry.otel.record_tokens` | دالة |
| `كوا_كور_تيليميتري_وتيل_ريكورد_خطأ` | `cua_core.telemetry.otel.record_error` | دالة |
| `كوا_كور_تيليميتري_وتيل_ريكورد_وبيراتيون` | `cua_core.telemetry.otel.record_operation` | دالة |
| `كوا_كور_تيليميتري_وتيل_هل_وتيل_ينابليد` | `cua_core.telemetry.otel.is_otel_enabled` | دالة |
| `كوا_كور_تيليميتري_وتيل_ينسترومينت_اسينك` | `cua_core.telemetry.otel.instrument_async` | دالة |
| `كوا_كور_تيليميتري_وتيل_ينسترومينت_تزامن` | `cua_core.telemetry.otel.instrument_sync` | دالة |
| `كوا_كور_هتب_كوا_فيرسيون_هيديرس` | `cua_core.http.cua_version_headers` | دالة |
| `كوا_كور_CUA_كلينت_فيرسيون_هيدير` | `cua_core.CUA_CLIENT_VERSION_HEADER` | ثابت |
| `كوا_كور_تيليميتري_بوسثوج_بوبليك_بوسثوج_API_KEY` | `cua_core.telemetry.posthog.PUBLIC_POSTHOG_API_KEY` | ثابت |
| `كوا_كور_تيليميتري_بوسثوج_بوبليك_بوسثوج_HOST` | `cua_core.telemetry.posthog.PUBLIC_POSTHOG_HOST` | ثابت |
| `كوا_كور_تيليميتري_وتيل_افتراضي_OTEL_يندبوينت` | `cua_core.telemetry.otel.DEFAULT_OTEL_ENDPOINT` | ثابت |
| `كوا_كور_هتب_CUA_كلينت_فيرسيون_هيدير` | `cua_core.http.CUA_CLIENT_VERSION_HEADER` | ثابت |
