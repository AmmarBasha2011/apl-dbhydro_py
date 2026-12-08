"""مولّد تلقائياً — مكتبة dbhydro_py لـ APL.

مكتبة dbhydro_py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dbhydro_py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DBHYDRO_PY_FUNCS = {
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي": "dbhydro_py.api.DbHydroApi",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_جلب_اجريجات": "dbhydro_py.api.DbHydroApi.get_aggregate",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_جلب_بيريود_من_ريكورد": "dbhydro_py.api.DbHydroApi.get_period_of_record",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_جلب_ديلي_بيانات": "dbhydro_py.api.DbHydroApi.get_daily_data",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_جلب_ريل_وقت": "dbhydro_py.api.DbHydroApi.get_real_time",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_جلب_سينتشرونيز": "dbhydro_py.api.DbHydroApi.get_synchronize",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_جلب_نيكسراد_بوليجون_بيانات": "dbhydro_py.api.DbHydroApi.get_nexrad_polygon_data",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_جلب_نيكسراد_بيكسيل_بيانات": "dbhydro_py.api.DbHydroApi.get_nexrad_pixel_data",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_جلب_واتير_كواليتي": "dbhydro_py.api.DbHydroApi.get_water_quality",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_جلب_وقت_سيريس": "dbhydro_py.api.DbHydroApi.get_time_series",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_جلب_وقت_سيريس_اريثميتيك": "dbhydro_py.api.DbHydroApi.get_time_series_arithmetic",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_جلب_ينتيربولات": "dbhydro_py.api.DbHydroApi.get_interpolate",
    "دبهيدرو_بي_ابي_دب_هيدرو_ابي_ويث_افتراضي_ادابتير": "dbhydro_py.api.DbHydroApi.with_default_adapter",
    "دبهيدرو_بي_ريست_ادابتيرس_ريست_ادابتير_أساس_ريست_ادابتير_أساس": "dbhydro_py.rest_adapters.rest_adapter_base.RestAdapterBase",
    "دبهيدرو_بي_ريست_ادابتيرس_ريست_ادابتير_أساس_ريست_ادابتير_أساس_احذف": "dbhydro_py.rest_adapters.rest_adapter_base.RestAdapterBase.delete",
    "دبهيدرو_بي_ريست_ادابتيرس_ريست_ادابتير_أساس_ريست_ادابتير_أساس_بوست": "dbhydro_py.rest_adapters.rest_adapter_base.RestAdapterBase.post",
    "دبهيدرو_بي_ريست_ادابتيرس_ريست_ادابتير_أساس_ريست_ادابتير_أساس_جلب": "dbhydro_py.rest_adapters.rest_adapter_base.RestAdapterBase.get",
    "دبهيدرو_بي_ريست_ادابتيرس_ريست_ادابتير_ريكويستس_ريست_ادابتير_ريكويستس": "dbhydro_py.rest_adapters.rest_adapter_requests.RestAdapterRequests",
    "دبهيدرو_بي_ريست_ادابتيرس_ريست_ادابتير_ريكويستس_ريست_ادابتير_ريكويستس_احذف": "dbhydro_py.rest_adapters.rest_adapter_requests.RestAdapterRequests.delete",
    "دبهيدرو_بي_ريست_ادابتيرس_ريست_ادابتير_ريكويستس_ريست_ادابتير_ريكويستس_بوست": "dbhydro_py.rest_adapters.rest_adapter_requests.RestAdapterRequests.post",
    "دبهيدرو_بي_ريست_ادابتيرس_ريست_ادابتير_ريكويستس_ريست_ادابتير_ريكويستس_جلب": "dbhydro_py.rest_adapters.rest_adapter_requests.RestAdapterRequests.get",
    "دبهيدرو_بي_موديلس_ترانسبورت_نتيجة_نتيجة": "dbhydro_py.models.transport.result.Result",
    "دبهيدرو_بي_موديلس_ريسبونسيس_أساس_ابي_ريسبونس_أساس": "dbhydro_py.models.responses.base.ApiResponseBase",
    "دبهيدرو_بي_موديلس_ريسبونسيس_أساس_ابي_ريسبونس_أساس_فروم_قاموس_أساس": "dbhydro_py.models.responses.base.ApiResponseBase.from_dict_base",
    "دبهيدرو_بي_موديلس_ريسبونسيس_أساس_ستاتوس": "dbhydro_py.models.responses.base.Status",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس": "dbhydro_py.models.responses.aggregate.AggregateResponse",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_إلى_داتافرام": "dbhydro_py.models.responses.aggregate.AggregateResponse.to_dataframe",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_بيانات_عدد": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_data_count",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_بيانات_كاونتس_حسب_مفتاح": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_data_counts_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_تاجيد_ينتيرفالس": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_tagged_intervals",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_تيميسبانس": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_timespans",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_تيميستامب_مدى": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_timestamp_range",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_ستاتيستيك_أنواع": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_statistic_types",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_ستاتيستيك_سوماري": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_statistic_summary",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_قيم": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_values",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_قيمة_رانجيس_حسب_مفتاح": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_value_ranges_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_قيمة_مدى": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_value_range",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_كواليتي_سوماري": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_quality_summary",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_كواليتي_كوديس": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_quality_codes",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_لاتيست_قيم_حسب_مفتاح": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_latest_values_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_متوسط_قيم_حسب_مفتاح": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_average_values_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_مفاتيح": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_keys",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_وريجينس": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_origins",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_وقت_كوفيراج_حسب_مفتاح": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_time_coverage_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_يرليست_قيم_حسب_مفتاح": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_earliest_values_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_ينتيرفالس_حسب_ستاتيستيك": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_intervals_by_statistic",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_ينتيرفالس_حسب_مفتاح_اند_ستاتيستيك": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_intervals_by_key_and_statistic",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_جلب_ينتيرفالس_فور_مفتاح": "dbhydro_py.models.responses.aggregate.AggregateResponse.get_intervals_for_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_صفّي_حسب_ستاتيستيك": "dbhydro_py.models.responses.aggregate.AggregateResponse.filter_by_statistic",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_صفّي_حسب_كواليتي": "dbhydro_py.models.responses.aggregate.AggregateResponse.filter_by_quality",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_صفّي_حسب_مفتاح": "dbhydro_py.models.responses.aggregate.AggregateResponse.filter_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_صفّي_حسب_وريجين": "dbhydro_py.models.responses.aggregate.AggregateResponse.filter_by_origin",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_فروم_قاموس": "dbhydro_py.models.responses.aggregate.AggregateResponse.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ريسبونس_يملك_بيانات": "dbhydro_py.models.responses.aggregate.AggregateResponse.has_data",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ينتيرفال": "dbhydro_py.models.responses.aggregate.AggregateInterval",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_اجريجات_ينتيرفال_فروم_قاموس": "dbhydro_py.models.responses.aggregate.AggregateInterval.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_تاج": "dbhydro_py.models.responses.aggregate.Tag",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_تاج_فروم_قاموس": "dbhydro_py.models.responses.aggregate.Tag.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_تيميسبان": "dbhydro_py.models.responses.aggregate.Timespan",
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_تيميسبان_فروم_قاموس": "dbhydro_py.models.responses.aggregate.Timespan.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت": "dbhydro_py.models.responses.point.Point",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس": "dbhydro_py.models.responses.point.PointResponse",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_إلى_داتافرام": "dbhydro_py.models.responses.point.PointResponse.to_dataframe",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_بوينتس_حسب_كواليتي": "dbhydro_py.models.responses.point.PointResponse.get_points_by_quality",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_بيانات_عدد": "dbhydro_py.models.responses.point.PointResponse.get_data_count",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_تيميستامب_مدى": "dbhydro_py.models.responses.point.PointResponse.get_timestamp_range",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_تيميستامبس": "dbhydro_py.models.responses.point.PointResponse.get_timestamps",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_فاليد_بوينتس": "dbhydro_py.models.responses.point.PointResponse.get_valid_points",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_قيم": "dbhydro_py.models.responses.point.PointResponse.get_values",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_قيمة_مدى": "dbhydro_py.models.responses.point.PointResponse.get_value_range",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_كواليتي_سوماري": "dbhydro_py.models.responses.point.PointResponse.get_quality_summary",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_كواليتي_كوديس": "dbhydro_py.models.responses.point.PointResponse.get_quality_codes",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_لاتيست_قيمة": "dbhydro_py.models.responses.point.PointResponse.get_latest_value",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_متوسط_قيمة": "dbhydro_py.models.responses.point.PointResponse.get_average_value",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_نول_عدد": "dbhydro_py.models.responses.point.PointResponse.get_null_count",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_جلب_يرليست_قيمة": "dbhydro_py.models.responses.point.PointResponse.get_earliest_value",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_صفّي_حسب_كواليتي": "dbhydro_py.models.responses.point.PointResponse.filter_by_quality",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_فروم_قاموس": "dbhydro_py.models.responses.point.PointResponse.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_يملك_بيانات": "dbhydro_py.models.responses.point.PointResponse.has_data",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_ريسبونس_يملك_نول_بوينتس": "dbhydro_py.models.responses.point.PointResponse.has_null_points",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_بوينت_فروم_قاموس": "dbhydro_py.models.responses.point.Point.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس": "dbhydro_py.models.responses.synchronize.SynchronizeResponse",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_إلى_داتافرام": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.to_dataframe",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_بيانات_عدد": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_data_count",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_بيانات_كاونتس_حسب_ستاتيون": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_data_counts_by_station",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_تيميستامب_مدى": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_timestamp_range",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_تيميستامبس": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_timestamps",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_ستاتيون_بيانات": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_station_data",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_ستاتيون_قيم": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_station_values",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_ستاتيون_يدس": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_station_ids",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_ستاتيونس": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_stations",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_قيم_حسب_ستاتيون_اند_كواليتي": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_values_by_station_and_quality",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_قيم_عند_تيميستامب": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_values_at_timestamp",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_قيمة_رانجيس": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_value_ranges",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_كواليتي_سوماري": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_quality_summary",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_كواليتي_كوديس": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_quality_codes",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_لاتيست_قيم": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_latest_values",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_متوسط_قيم": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_average_values",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_وريجينس": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_origins",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_جلب_يرليست_قيم": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.get_earliest_values",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_صفّي_حسب_كواليتي": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.filter_by_quality",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_صفّي_حسب_وريجين": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.filter_by_origin",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_فروم_قاموس": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ريسبونس_يملك_بيانات": "dbhydro_py.models.responses.synchronize.SynchronizeResponse.has_data",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_قيمة": "dbhydro_py.models.responses.synchronize.SynchronizeValue",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_قيمة_فروم_قاموس": "dbhydro_py.models.responses.synchronize.SynchronizeValue.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ينتري": "dbhydro_py.models.responses.synchronize.SynchronizeEntry",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_سينتشرونيز_ينتري_فروم_قاموس": "dbhydro_py.models.responses.synchronize.SynchronizeEntry.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_واتير_كواليتي_واتير_كواليتي_ريسبونس": "dbhydro_py.models.responses.water_quality.WaterQualityResponse",
    "دبهيدرو_بي_موديلس_ريسبونسيس_واتير_كواليتي_واتير_كواليتي_ريسبونس_إلى_داتافرام": "dbhydro_py.models.responses.water_quality.WaterQualityResponse.to_dataframe",
    "دبهيدرو_بي_موديلس_ريسبونسيس_واتير_كواليتي_واتير_كواليتي_ريسبونس_فروم_قاموس": "dbhydro_py.models.responses.water_quality.WaterQualityResponse.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_واتير_كواليتي_واتير_كواليتي_قيمة": "dbhydro_py.models.responses.water_quality.WaterQualityValue",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_باراميتير": "dbhydro_py.models.responses.time_series.Parameter",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_باراميتير_كود": "dbhydro_py.models.responses.time_series.ParameterCode",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_بيريود_من_ريكورد": "dbhydro_py.models.responses.time_series.PeriodOfRecord",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_جيو_لوكاتيون": "dbhydro_py.models.responses.time_series.GeoLocation",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_جيوج_لوكاتيون": "dbhydro_py.models.responses.time_series.GeogLocation",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_ريفيرينك_يليفاتيون": "dbhydro_py.models.responses.time_series.ReferenceElevation",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_ساورك_معلومات": "dbhydro_py.models.responses.time_series.SourceInfo",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_سوماري": "dbhydro_py.models.responses.time_series.Summary",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_سيت_كود": "dbhydro_py.models.responses.time_series.SiteCode",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وبسيرفاتيون_قيمة": "dbhydro_py.models.responses.time_series.ObservationValue",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس": "dbhydro_py.models.responses.time_series.TimeSeriesResponse",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_إلى_داتافرام": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.to_dataframe",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_جلب_باراميتير_كوديس": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.get_parameter_codes",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_جلب_باراميتير_ناميس": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.get_parameter_names",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_جلب_بيانات_عدد": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.get_data_count",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_جلب_بيانات_فور_سيت": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.get_data_for_site",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_جلب_بيانات_كاونتس_حسب_سيت": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.get_data_counts_by_site",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_جلب_تاريخ_مدى": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.get_date_range",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_جلب_سيت_كوديس": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.get_site_codes",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_جلب_سيت_ناميس": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.get_site_names",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_جلب_قيمة_رانجيس": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.get_value_ranges",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_جلب_كواليتي_سوماري": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.get_quality_summary",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_جلب_لاتيست_قيم": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.get_latest_values",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_صفّي_حسب_كواليتي": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.filter_by_quality",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_فروم_قاموس": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ريسبونس_يملك_بيانات": "dbhydro_py.models.responses.time_series.TimeSeriesResponse.has_data",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ينتري": "dbhydro_py.models.responses.time_series.TimeSeriesEntry",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_وقت_سيريس_ينتري_فروم_قاموس": "dbhydro_py.models.responses.time_series.TimeSeriesEntry.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_ونيت": "dbhydro_py.models.responses.time_series.Unit",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_تاج": "dbhydro_py.models.responses.interpolate.InterpolateTag",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_تاج_فروم_قاموس": "dbhydro_py.models.responses.interpolate.InterpolateTag.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس": "dbhydro_py.models.responses.interpolate.InterpolateResponse",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_إلى_داتافرام": "dbhydro_py.models.responses.interpolate.InterpolateResponse.to_dataframe",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_بيانات_عدد": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_data_count",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_بيانات_كاونتس_حسب_مفتاح": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_data_counts_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_تاجيد_ينتريس": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_tagged_entries",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_تيميستامب_مدى": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_timestamp_range",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_تيميستامبس": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_timestamps",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_قيم": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_values",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_قيمة_رانجيس_حسب_مفتاح": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_value_ranges_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_قيمة_مدى": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_value_range",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_كواليتي_سوماري": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_quality_summary",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_كواليتي_كوديس": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_quality_codes",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_لاتيست_قيمة_حسب_مفتاح": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_latest_value_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_متوسط_قيم_حسب_مفتاح": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_average_values_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_مفاتيح": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_keys",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_مفتاح_أنواع": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_key_types",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_وريجينس": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_origins",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_يرليست_قيمة_حسب_مفتاح": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_earliest_value_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_ينتريس_حسب_مفتاح_اند_كواليتي": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_entries_by_key_and_quality",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_جلب_ينتريس_فور_مفتاح": "dbhydro_py.models.responses.interpolate.InterpolateResponse.get_entries_for_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_صفّي_حسب_كواليتي": "dbhydro_py.models.responses.interpolate.InterpolateResponse.filter_by_quality",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_صفّي_حسب_مفتاح": "dbhydro_py.models.responses.interpolate.InterpolateResponse.filter_by_key",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_صفّي_حسب_وريجين": "dbhydro_py.models.responses.interpolate.InterpolateResponse.filter_by_origin",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_فروم_قاموس": "dbhydro_py.models.responses.interpolate.InterpolateResponse.from_dict",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ريسبونس_يملك_بيانات": "dbhydro_py.models.responses.interpolate.InterpolateResponse.has_data",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ينتري": "dbhydro_py.models.responses.interpolate.InterpolateEntry",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_ينتيربولات_ينتري_فروم_قاموس": "dbhydro_py.models.responses.interpolate.InterpolateEntry.from_dict",
    "دبهيدرو_بي_وتيلس_داتاكلاس_فروم_قاموس": "dbhydro_py.utils.dataclass_from_dict",
    "دبهيدرو_بي_يكسيبتيونس_دب_هيدرو_استثناء": "dbhydro_py.exceptions.DbHydroException",
}

DBHYDRO_PY_CONSTS = {
    "دبهيدرو_بي_موديلس_ريسبونسيس_اجريجات_TYPE_تشيكينج": "dbhydro_py.models.responses.aggregate.TYPE_CHECKING",
    "دبهيدرو_بي_موديلس_ريسبونسيس_بوينت_TYPE_تشيكينج": "dbhydro_py.models.responses.point.TYPE_CHECKING",
    "دبهيدرو_بي_موديلس_ريسبونسيس_سينتشرونيز_TYPE_تشيكينج": "dbhydro_py.models.responses.synchronize.TYPE_CHECKING",
    "دبهيدرو_بي_موديلس_ريسبونسيس_واتير_كواليتي_TYPE_تشيكينج": "dbhydro_py.models.responses.water_quality.TYPE_CHECKING",
    "دبهيدرو_بي_موديلس_ريسبونسيس_وقت_سيريس_TYPE_تشيكينج": "dbhydro_py.models.responses.time_series.TYPE_CHECKING",
    "دبهيدرو_بي_موديلس_ريسبونسيس_ينتيربولات_TYPE_تشيكينج": "dbhydro_py.models.responses.interpolate.TYPE_CHECKING",
}

IMPORT_MODULES = ['dbhydro_py', 'dbhydro_py.api', 'dbhydro_py.exceptions', 'dbhydro_py.models.responses.aggregate', 'dbhydro_py.models.responses.base', 'dbhydro_py.models.responses.interpolate', 'dbhydro_py.models.responses.point', 'dbhydro_py.models.responses.synchronize', 'dbhydro_py.models.responses.time_series', 'dbhydro_py.models.responses.water_quality', 'dbhydro_py.models.transport.result', 'dbhydro_py.rest_adapters.rest_adapter_base', 'dbhydro_py.rest_adapters.rest_adapter_requests', 'dbhydro_py.utils']
IMPORT_CHECK = r"(?<![\w.])(?:dbhydro_py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DBHYDRO_PY_HELP = [
    "# dbhydro_py - مكتبة dbhydro_py للغة APL",
]

_DBHYDRO_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dbhydro_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DBHYDRO_PY_CONSTS:
        return DBHYDRO_PY_CONSTS[word]
    if word in DBHYDRO_PY_FUNCS:
        return DBHYDRO_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DBHYDRO_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DBHYDRO_PY_TOKEN.sub(_dbhydro_py_replace, text)
