import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    if daily_df is None or daily_df.empty:
        raise ValueError("读取的数据为空，请检查日期范围或者数据源")

    def calculate_factor(group):
        group['factor'] = group['close'].pct_change().rolling(22).std() + \
                          (group['close'] / group['close'].rolling(22).mean()).rolling(22).std()
        return group

    daily_df = daily_df.groupby('Code').apply(calculate_factor)

    daily_df['factor'] = daily_df['factor'].fillna(0)
    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]