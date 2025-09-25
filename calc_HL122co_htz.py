import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    daily_df['correlation'] = daily_df.groupby('Code').apply(
        lambda x: x['high'].rolling(122).corr(x['low'])
    ).reset_index(level=0, drop=True)
    
    daily_df['correlation'] = daily_df['correlation'].fillna(0)
    factor_df = daily_df.pivot_table(index='Date', columns='Code', values='correlation')
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]