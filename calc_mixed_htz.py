from GetBSEData import getBSEData
import pandas as pd
import numpy as np
from dw_data.dw_gatha import dw

"日频相关性"
def calc_factor_accu_01_22(date_s, date_e):
  # 数据预处理
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=10)[0])
    daily_df = read_bse_daily_data(use_date_s, date_e)
        
    corr_df = pd.DataFrame(index=close.index, columns=close.columns)
    for date in close.index:
        price = close.loc[date]
        vol = volume.loc[date] / volume.loc[date].sum()  # 成交量占比
        corr = price.corr(vol)
        corr_df.loc[date] = corr
    return corr_df.rolling(window).mean()

    factor_dict = {'price_volume_corr': calc_price_volume_corr(),}
    
    # 对结果进行日期筛选
    for factor_name in factor_dict:
        factor_dict[factor_name] = factor_dict[factor_name][factor_dict[factor_name].index >= date_s]
    
    return factor_dict