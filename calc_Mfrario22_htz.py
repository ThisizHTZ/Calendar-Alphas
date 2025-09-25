import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    """
    日频因子：个股当日收益率 ÷ 过去 22 日收益率均值
    仅用 close 计算，返回 Date × Code 的面板
    """

    # 1. 交易日对齐（22 天 + 缓冲）
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=30)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)   # 返回字段见图片
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    # 3. 日对日收益率
    daily_df['ret'] = daily_df.groupby('Code')['close'].pct_change()

    # 4. 过去 22 日收益率均值
    daily_df['ret_mean22'] = (
        daily_df.groupby('Code')['ret']
                .transform(lambda x: x.rolling(22).mean())
    )

    # 5. 相对强弱因子
    daily_df['factor'] = (
        daily_df['ret'] / daily_df['ret_mean22']
    ).replace([np.inf, -np.inf], np.nan).fillna(0)

    # 6. pivot 成 Date×Code
    factor_df = (daily_df.pivot_table(index='Date', columns='Code', values='factor').loc[date_s:date_e])

    return factor_df