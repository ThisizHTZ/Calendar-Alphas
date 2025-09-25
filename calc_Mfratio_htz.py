import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s: str, date_e: str) -> pd.DataFrame:
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    moneyflow_df = getBSEData.get_bse_money_flow_data(use_date_s, date_e)

    if moneyflow_df.empty:
        raise ValueError("资金流向数据为空，请检查输入日期范围或数据源。")

    required_columns = ['Date', 'Code', 'net_pct_m']
    missing_columns = [col for col in required_columns if col not in moneyflow_df.columns]
    if missing_columns:
        raise ValueError(f"资金流向数据缺少必要字段：{missing_columns}")

    # 3. 计算因子：超大单净流入占比的 22 日滚动标准差
    moneyflow_df['factor'] = (
        moneyflow_df.groupby('Code')['net_pct_m']
                    .transform(lambda x: x.rolling(22).std())
                    .fillna(0)  # 填充缺失值为 0
    )

    # 4. 将数据透视为面板形式，并裁剪日期范围
    factor_df = (
        moneyflow_df.pivot_table(index='Date', columns='Code', values='factor')
                    .loc[date_s:date_e]
    )

    if factor_df.empty:
        raise ValueError("因子计算结果为空，请检查输入日期范围或数据处理逻辑。")

    return factor_df