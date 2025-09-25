import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df.index = pd.to_datetime(daily_df.index)

    # 计算日收益率的122日滚动标准差
    daily_df['cstd'] = daily_df['close'].pct_change().rolling(122).std()

    # 计算122日滚动平均标准差
    daily_df['cstd_m'] = daily_df['cstd'].rolling(122).mean()

    daily_df['factor'] = daily_df['cstd'].rolling(22).corr(daily_df['cstd_m'])
    daily_df['factor'] = daily_df['factor'].fillna(0)

    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]