import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df.index = pd.to_datetime(daily_df.index)

    # 使用 groupby 按股票代码分组
    def calculate_factor(group):
        # 计算前复权因子
        group['factor'] = (group['close'] / group['PreCloseFqPre'] - 1) * (group['money'] / 1e8)
        return group

    daily_df = daily_df.groupby('Code').apply(calculate_factor)
    daily_df['factor'] = daily_df['factor'].fillna(0)
    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]