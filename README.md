Last updated: 2026-12-04

# مكتبة python_interface للغة APL

مكتبة interface للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `interface`.

## التثبيت

```
عمار مكتبة تحميل python_interface
```

أو من داخل مشروعك:

```apl
استورد interface
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `interface`، فلازم تكون متسطبة:

```
pip install python-interface
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 30، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينتيرفاك_تيبيتشيك_انوتاتيونس_كومباتيبل` | `interface.typecheck.annotations_compatible` | دالة |
| `ينتيرفاك_تيبيتشيك_بارامس_كومباتيبل` | `interface.typecheck.params_compatible` | دالة |
| `ينتيرفاك_تيبيتشيك_بوسيتيونالس_كومباتيبل` | `interface.typecheck.positionals_compatible` | دالة |
| `ينتيرفاك_تيبيتشيك_كومباتيبل` | `interface.typecheck.compatible` | دالة |
| `ينتيرفاك_تيبيتشيك_كيوردس_كومباتيبل` | `interface.typecheck.keywords_compatible` | دالة |
| `ينتيرفاك_تيبيتشيك_هل_بوسيتيونال` | `interface.typecheck.is_positional` | دالة |
| `ينتيرفاك_تيبيتشيك_يملك_افتراضي` | `interface.typecheck.has_default` | دالة |
| `ينتيرفاك_تيبيد_سيجناتور_تيبيد_سيجناتور` | `interface.typed_signature.TypedSignature` | دالة |
| `ينتيرفاك_تيبيد_سيجناتور_يكستراكت_فونك` | `interface.typed_signature.extract_func` | دالة |
| `ينتيرفاك_فورماتينج_بوليتيد_قائمة` | `interface.formatting.bulleted_list` | دالة |
| `ينتيرفاك_فونكتيونال_دزيب` | `interface.functional.dzip` | دالة |
| `ينتيرفاك_فونكتيونال_فالفيلتير` | `interface.functional.valfilter` | دالة |
| `ينتيرفاك_فونكتيونال_كومبليمينت` | `interface.functional.complement` | دالة |
| `ينتيرفاك_فونكتيونال_كيسورتيد` | `interface.functional.keysorted` | دالة |
| `ينتيرفاك_فونكتيونال_كيفيلتير` | `interface.functional.keyfilter` | دالة |
| `ينتيرفاك_فونكتيونال_منزلق_نافذة` | `interface.functional.sliding_window` | دالة |
| `ينتيرفاك_كومبات_اضمم_الأطول` | `interface.compat.zip_longest` | دالة |
| `ينتيرفاك_كومبات_ريس_فروم` | `interface.compat.raise_from` | دالة |
| `ينتيرفاك_كومبات_فيوكيس` | `interface.compat.viewkeys` | دالة |
| `ينتيرفاك_كومبات_ويث_ميتاكلاس` | `interface.compat.with_metaclass` | دالة |
| `ينتيرفاك_وتيلس_فريد` | `interface.utils.unique` | دالة |
| `ينتيرفاك_وتيلس_هل_ا` | `interface.utils.is_a` | دالة |
| `ينتيرفاك_ينتيرفاك_ستاتيك_جلب_نوع_اتر` | `interface.interface.static_get_type_attr` | دالة |
| `ينتيرفاك_ينتيرفاك_فورمات_يفاك_ميثود_دوكس` | `interface.interface.format_iface_method_docs` | دالة |
| `ينتيرفاك_ينتيرفاك_يمبليمينتس_ميتا` | `interface.interface.ImplementsMeta` | دالة |
| `ينتيرفاك_ينتيرفاك_يمبليمينتس_ميتا_ينتيرفاسيس` | `interface.interface.ImplementsMeta.interfaces` | دالة |
| `ينتيرفاك_ينتيرفاك_ينتيرفاك` | `interface.interface.Interface` | دالة |
| `ينتيرفاك_ينتيرفاك_ينتيرفاك_ميتا` | `interface.interface.InterfaceMeta` | دالة |
| `ينتيرفاك_ينتيرفاك_ينتيرفاك_ميتا_فيريفي` | `interface.interface.InterfaceMeta.verify` | دالة |
| `ينتيرفاك_ينتيرفاك_ينفاليد_يمبليمينتاتيون` | `interface.interface.InvalidImplementation` | دالة |
| `ينتيرفاك_كومبات_PY2` | `interface.compat.PY2` | ثابت |
| `ينتيرفاك_كومبات_PY3` | `interface.compat.PY3` | ثابت |
