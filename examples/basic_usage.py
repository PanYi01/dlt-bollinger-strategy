#!/usr/bin/env python3
"""
基础用法示例
"""

import sys
sys.path.insert(0, '..')

from dlt_strategy import DLTBollingerStrategy


def main():
    # 初始化策略
    strategy = DLTBollingerStrategy(
        data_path='../data/dlt_history.csv',
        config={
            'analysis_periods': 50,
            'hot_number_ratio': 0.7
        }
    )
    
    # 加载数据
    strategy.load_data()
    print(f"✅ 已加载 {len(strategy.data)} 期历史数据\n")
    
    # 分析趋势
    analysis = strategy.analyze_trend()
    strategy.print_analysis(analysis)
    
    # 生成10组号码
    print("\n" + "="*60)
    results = strategy.generate_numbers(count=10)
    strategy.print_generated_numbers(results)


if __name__ == '__main__':
    main()
