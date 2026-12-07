"""مولّد تلقائياً — مكتبة antchain لـ APL.

مكتبة antchain للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية antchain، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANTCHAIN_FUNCS = {
    "انتشين_تدفق_اطّلع": "antchain.stream.peek",
    "انتشين_تدفق_بدء": "antchain.stream.Start",
    "انتشين_تدفق_تدفق": "antchain.stream.Stream",
    "انتشين_تدفق_تدفق_بروسيس": "antchain.stream.Stream.process",
    "انتشين_تدفق_صفّي_لاشيء": "antchain.stream.filter_none",
    "انتشين_تدفق_كوليكت_آخر": "antchain.stream.collect_last",
    "انتشين_تدفق_كوليكت_أدنى": "antchain.stream.collect_min",
    "انتشين_تدفق_كوليكت_أقصى": "antchain.stream.collect_max",
    "انتشين_تدفق_كوليكت_أول": "antchain.stream.collect_first",
    "انتشين_تدفق_كوليكت_افج": "antchain.stream.collect_avg",
    "انتشين_تدفق_كوليكت_صف": "antchain.stream.collect_tuple",
    "انتشين_تدفق_كوليكت_ضبط": "antchain.stream.collect_set",
    "انتشين_تدفق_كوليكت_عدد": "antchain.stream.collect_count",
    "انتشين_تدفق_كوليكت_قائمة": "antchain.stream.collect_list",
    "انتشين_تدفق_كوليكت_مجموع": "antchain.stream.collect_sum",
    "انتشين_ستراتيجي_ستراتيجي_فاكتوري": "antchain.strategy.StrategyFactory",
    "انتشين_ستراتيجي_ستراتيجي_فاكتوري_بروسيس": "antchain.strategy.StrategyFactory.process",
    "انتشين_ستراتيجي_ستراتيجي_فاكتوري_جلب_بروسيسور": "antchain.strategy.StrategyFactory.get_processor",
    "انتشين_ستراتيجي_ستراتيجي_فاكتوري_صفّي": "antchain.strategy.StrategyFactory.filter",
    "انتشين_ستراتيجي_ستراتيجي_فاكتوري_كل_اربط": "antchain.strategy.StrategyFactory.all_join",
    "انتشين_ستراتيجي_ستراتيجي_فاكتوري_مولتي": "antchain.strategy.StrategyFactory.multi",
    "انتشين_ستراتيجي_ستراتيجي_فاكتوري_ميرج": "antchain.strategy.StrategyFactory.merge",
    "انتشين_ستراتيجي_ستراتيجي_فاكتوري_واحد": "antchain.strategy.StrategyFactory.one",
    "انتشين_ستراتيجي_ستراتيجي_فاكتوري_يسار_اربط": "antchain.strategy.StrategyFactory.left_join",
    "انتشين_ستراتيجي_ستراتيجي_فاكتوري_ينيت": "antchain.strategy.StrategyFactory.init",
    "انتشين_فاليداتورس_فاليدات_اربط_كونديتيونس": "antchain.validators.validate_join_conditions",
    "انتشين_فاليداتورس_فاليدات_صفّي_فونكتيون": "antchain.validators.validate_filter_function",
    "انتشين_فاليداتورس_فاليدات_فونكتيون_ارجس_عدد": "antchain.validators.validate_function_args_count",
    "انتشين_وتيلس_باتش_بروسيس_بيانات": "antchain.utils.batch_process_data",
    "انتشين_وتيلس_جلب_اربط_شرط": "antchain.utils.get_join_condition",
    "انتشين_وتيلس_جلب_باراميتير_افتراضي_قيمة": "antchain.utils.get_parameter_default_value",
    "انتشين_وتيلس_جلب_تدفق_حجم": "antchain.utils.get_stream_size",
    "انتشين_وتيلس_جلب_فونكتيون_ارجس_عدد": "antchain.utils.get_function_args_count",
    "انتشين_وتيلس_جلب_فونكتيون_ريتورن_نوع": "antchain.utils.get_function_return_type",
    "انتشين_وتيلس_جمّع_حسب": "antchain.utils.group_by",
    "انتشين_وتيلس_مابينج": "antchain.utils.mapping",
    "انتشين_يكسيبتيونس_اربط_خطأ": "antchain.exceptions.JoinError",
    "انتشين_يكسيبتيونس_انت_سلسلة_خطأ": "antchain.exceptions.AntChainError",
    "انتشين_يكسيبتيونس_باتش_بروسيس_خطأ": "antchain.exceptions.BatchProcessError",
    "انتشين_يكسيبتيونس_بروسيسينج_خطأ": "antchain.exceptions.ProcessingError",
    "انتشين_يكسيبتيونس_ستراتيجي_خطأ": "antchain.exceptions.StrategyError",
    "انتشين_يكسيبتيونس_فاليداتيون_خطأ": "antchain.exceptions.ValidationError",
    "انتشين_يكسيبتيونس_يليمينت_خطأ": "antchain.exceptions.ElementError",
    "انتشين_يليمينت_يليمينت": "antchain.element.Element",
}

ANTCHAIN_CONSTS = {
}

IMPORT_MODULES = ['antchain', 'antchain.element', 'antchain.exceptions', 'antchain.strategy', 'antchain.stream', 'antchain.utils', 'antchain.validators']
IMPORT_CHECK = r"(?<![\w.])(?:antchain)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANTCHAIN_HELP = [
    "# antchain - مكتبة antchain للغة APL",
]

_ANTCHAIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _antchain_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANTCHAIN_CONSTS:
        return ANTCHAIN_CONSTS[word]
    if word in ANTCHAIN_FUNCS:
        return ANTCHAIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANTCHAIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANTCHAIN_TOKEN.sub(_antchain_replace, text)
