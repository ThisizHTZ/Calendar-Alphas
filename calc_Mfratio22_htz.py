import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s: str, date_e: str) -> pd.DataFrame:
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    moneyflow_df = getBSEData.get_bse_money_flow_data(use_date_s, date_e)

    required_columns = ['Date', 'Code', 'net_pct_l', 'net_pct_m', 'net_pct_s', 'TotalTradeAmount']
    missing_columns = [col for col in required_columns if col not in moneyflow_df.columns]
    if missing_columns:
        raise ValueError(f"资金流向数据缺少必要字段：{missing_columns}")

    # 3. 计算因子：3 日 + 20 日加权均值
    # 假设使用 'net_pct_l'（大单资金流向占比）作为因子的基础
    moneyflow_df['factor'] = (
        moneyflow_df.groupby('Code')['net_pct_l']  # 可以根据需求修改为其他字段，如 'net_pct_m' 或 'net_pct_s'
                    .transform(lambda x: (
                        x.rolling(3).mean().fillna(0) * 0.618 +
                        x.rolling(20).mean().fillna(0) * 0.382
                    ))
    )
    # 4. 将数据透视为面板形式，并裁剪日期范围
    factor_df = (
        moneyflow_df.pivot_table(index='Date', columns='Code', values='factor')
                    .loc[date_s:date_e]
    )
    if factor_df.empty:
        raise ValueError("因子计算结果为空，请检查输入日期范围或数据处理逻辑。")
    return factor_df