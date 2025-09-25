import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calculate_factor(daily_data_high):
    daily_return = daily_data_high / daily_data_high.pct_change() - 1
    rolling_std = daily_return.rolling(22).std()
    df_factor = rolling_std.fillna(0)
    return df_factor
    
def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    
    daily_df['factor'] = daily_df.groupby('Code')['high'].transform(calculate_factor)
    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")
    return factor_df[factor_df.index >= date_s]