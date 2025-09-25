import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 获取交易日
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    if daily_df is None or daily_df.empty:
        raise ValueError("读取的数据为空，请检查日期范围或者数据源")

    # 确保索引是日期格式
    daily_df.index = pd.to_datetime(daily_df.index)

    # 计算因子，并使用 groupby 按股票代码分组
    daily_df['factor'] = daily_df.groupby('Code').apply(
        lambda x: (x['close'] / x['PreCloseFqPre'] - 1).fillna(0)
    ).reset_index(level=0, drop=True)

    # 创建因子数据框
    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")

    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]