import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e, d=5):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=1)[0])
    min_df = getBSEData.read_bse_1min_data(use_date_s, date_e)
    shortcut = 2 * (min_df['high'] - min_df['low']) - np.abs(min_df['close'] - min_df['open'])
    
    min_df['illiq_minute'] = (shortcut / (min_df['volume'] + 1e-6)).replace(np.inf, np.nan).fillna(0)
    
    daily_factor = min_df.groupby(['Date', 'Code'], as_index=False)['illiq_minute'].mean()
    
    factor_df = daily_factor.pivot(index='Date', columns='Code', values='illiq_minute')

    factor_df = factor_df.fillna(0)
    
    return factor_df.loc[factor_df.index >= date_s]