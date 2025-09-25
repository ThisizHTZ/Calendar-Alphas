import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def rolling_slope_numpy(data_np, window_size):
    n_rows, n_cols = data_np.shape
    slopes = np.full((n_rows - window_size + 1, n_cols), np.nan)

    for i in range(n_rows - window_size + 1):
        y = data_np[i:i + window_size]
        x = np.arange(window_size)
        valid_mask = ~np.isnan(y).any(axis=1)
        if np.sum(valid_mask) > 1:  # 确保有足够的有效数据点
            slopes[i] = np.polyfit(x[valid_mask], y[valid_mask], 1)[0]
    return slopes

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])  # 确保窗口期足够
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    required_columns = ['close', 'low', 'Code', 'Date']
    daily_data_close = daily_df.pivot(index='Date', columns='Code', values='close')
    daily_data_low = daily_df.pivot(index='Date', columns='Code', values='low')
    df_test_np = daily_data_close.values
    window_size = 122
    slopes_pandas = rolling_slope_numpy(df_test_np, window_size)

    df_factor = pd.DataFrame(slopes_pandas, 
                             columns=daily_data_close.columns,
                             index=daily_data_close.index[window_size-1:])

    # 补充因子：计算 (收盘价 / 滚动最低价 - 1)
    rolling_min_low = daily_data_low.rolling(122).min()  # 计算122天的滚动最低价
    additional_factor = (daily_data_close / rolling_min_low - 1).fillna(0)
    factor_df = df_factor.add(additional_factor, fill_value=0)
    return factor_df[factor_df.index >= date_s]
