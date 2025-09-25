import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    
    daily_df.index = pd.to_datetime(daily_df.index)
    daily_df['factor'] = daily_df['close'].pct_change().rolling(22).std() - (daily_df['close'] / daily_df['close'].rolling(22).mean()).rolling(22).std()
    daily_df['factor'] = daily_df['factor'].fillna(0)
    # 创建因子数据框
    
    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]