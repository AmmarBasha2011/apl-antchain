# مكتبة antchain للغة APL

مكتبة antchain للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `antchain`.

## التثبيت

```
عمار مكتبة تحميل antchain
```

أو من داخل مشروعك:

```apl
استورد antchain
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `antchain`، فلازم تكون متسطبة:

```
pip install antchain
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 44، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انتشين_تدفق_اطّلع` | `antchain.stream.peek` | دالة |
| `انتشين_تدفق_بدء` | `antchain.stream.Start` | دالة |
| `انتشين_تدفق_تدفق` | `antchain.stream.Stream` | دالة |
| `انتشين_تدفق_تدفق_بروسيس` | `antchain.stream.Stream.process` | دالة |
| `انتشين_تدفق_صفّي_لاشيء` | `antchain.stream.filter_none` | دالة |
| `انتشين_تدفق_كوليكت_آخر` | `antchain.stream.collect_last` | دالة |
| `انتشين_تدفق_كوليكت_أدنى` | `antchain.stream.collect_min` | دالة |
| `انتشين_تدفق_كوليكت_أقصى` | `antchain.stream.collect_max` | دالة |
| `انتشين_تدفق_كوليكت_أول` | `antchain.stream.collect_first` | دالة |
| `انتشين_تدفق_كوليكت_افج` | `antchain.stream.collect_avg` | دالة |
| `انتشين_تدفق_كوليكت_صف` | `antchain.stream.collect_tuple` | دالة |
| `انتشين_تدفق_كوليكت_ضبط` | `antchain.stream.collect_set` | دالة |
| `انتشين_تدفق_كوليكت_عدد` | `antchain.stream.collect_count` | دالة |
| `انتشين_تدفق_كوليكت_قائمة` | `antchain.stream.collect_list` | دالة |
| `انتشين_تدفق_كوليكت_مجموع` | `antchain.stream.collect_sum` | دالة |
| `انتشين_ستراتيجي_ستراتيجي_فاكتوري` | `antchain.strategy.StrategyFactory` | دالة |
| `انتشين_ستراتيجي_ستراتيجي_فاكتوري_بروسيس` | `antchain.strategy.StrategyFactory.process` | دالة |
| `انتشين_ستراتيجي_ستراتيجي_فاكتوري_جلب_بروسيسور` | `antchain.strategy.StrategyFactory.get_processor` | دالة |
| `انتشين_ستراتيجي_ستراتيجي_فاكتوري_صفّي` | `antchain.strategy.StrategyFactory.filter` | دالة |
| `انتشين_ستراتيجي_ستراتيجي_فاكتوري_كل_اربط` | `antchain.strategy.StrategyFactory.all_join` | دالة |
| `انتشين_ستراتيجي_ستراتيجي_فاكتوري_مولتي` | `antchain.strategy.StrategyFactory.multi` | دالة |
| `انتشين_ستراتيجي_ستراتيجي_فاكتوري_ميرج` | `antchain.strategy.StrategyFactory.merge` | دالة |
| `انتشين_ستراتيجي_ستراتيجي_فاكتوري_واحد` | `antchain.strategy.StrategyFactory.one` | دالة |
| `انتشين_ستراتيجي_ستراتيجي_فاكتوري_يسار_اربط` | `antchain.strategy.StrategyFactory.left_join` | دالة |
| `انتشين_ستراتيجي_ستراتيجي_فاكتوري_ينيت` | `antchain.strategy.StrategyFactory.init` | دالة |
| `انتشين_فاليداتورس_فاليدات_اربط_كونديتيونس` | `antchain.validators.validate_join_conditions` | دالة |
| `انتشين_فاليداتورس_فاليدات_صفّي_فونكتيون` | `antchain.validators.validate_filter_function` | دالة |
| `انتشين_فاليداتورس_فاليدات_فونكتيون_ارجس_عدد` | `antchain.validators.validate_function_args_count` | دالة |
| `انتشين_وتيلس_باتش_بروسيس_بيانات` | `antchain.utils.batch_process_data` | دالة |
| `انتشين_وتيلس_جلب_اربط_شرط` | `antchain.utils.get_join_condition` | دالة |
| `انتشين_وتيلس_جلب_باراميتير_افتراضي_قيمة` | `antchain.utils.get_parameter_default_value` | دالة |
| `انتشين_وتيلس_جلب_تدفق_حجم` | `antchain.utils.get_stream_size` | دالة |
| `انتشين_وتيلس_جلب_فونكتيون_ارجس_عدد` | `antchain.utils.get_function_args_count` | دالة |
| `انتشين_وتيلس_جلب_فونكتيون_ريتورن_نوع` | `antchain.utils.get_function_return_type` | دالة |
| `انتشين_وتيلس_جمّع_حسب` | `antchain.utils.group_by` | دالة |
| `انتشين_وتيلس_مابينج` | `antchain.utils.mapping` | دالة |
| `انتشين_يكسيبتيونس_اربط_خطأ` | `antchain.exceptions.JoinError` | دالة |
| `انتشين_يكسيبتيونس_انت_سلسلة_خطأ` | `antchain.exceptions.AntChainError` | دالة |
| `انتشين_يكسيبتيونس_باتش_بروسيس_خطأ` | `antchain.exceptions.BatchProcessError` | دالة |
| `انتشين_يكسيبتيونس_بروسيسينج_خطأ` | `antchain.exceptions.ProcessingError` | دالة |
| `انتشين_يكسيبتيونس_ستراتيجي_خطأ` | `antchain.exceptions.StrategyError` | دالة |
| `انتشين_يكسيبتيونس_فاليداتيون_خطأ` | `antchain.exceptions.ValidationError` | دالة |
| `انتشين_يكسيبتيونس_يليمينت_خطأ` | `antchain.exceptions.ElementError` | دالة |
| `انتشين_يليمينت_يليمينت` | `antchain.element.Element` | دالة |
