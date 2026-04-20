#!/usr/bin/env python3
"""
超级大乐透布林线分析策略
DLT Bollinger Strategy

基于布林线技术分析方法的彩票号码预测策略
"""

import csv
import json
import random
import argparse
from datetime import datetime
from collections import Counter
from typing import List, Dict, Tuple, Optional


class DLTBollingerStrategy:
    """超级大乐透布林线策略类"""
    
    def __init__(self, data_path: str, config: Optional[Dict] = None):
        """
        初始化策略
        
        Args:
            data_path: 历史数据文件路径
            config: 配置参数
        """
        self.data_path = data_path
        self.data = []
        self.config = config or {
            "analysis_periods": 50,
            "hot_number_ratio": 0.7,
            "front_sum_tolerance": 15,
            "back_sum_tolerance": 4,
            "std_multiplier": 0.3
        }
        
    def load_data(self) -> None:
        """加载历史数据"""
        self.data = []
        with open(self.data_path, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                date = datetime.strptime(row['开奖日期'], '%Y-%m-%d')
                front = sorted([
                    int(row['前区1']), int(row['前区2']), int(row['前区3']),
                    int(row['前区4']), int(row['前区5'])
                ])
                back = sorted([int(row['后区1']), int(row['后区2'])])
                
                self.data.append({
                    'issue': row['期号'],
                    'date': date,
                    'front': front,
                    'back': back,
                    'front_sum': sum(front),
                    'back_sum': sum(back),
                    'middle': (sum(front) + sum(back)) / 2
                })
        
        # 按日期排序
        self.data = sorted(self.data, key=lambda x: x['date'])
        
    def analyze_trend(self, periods: Optional[int] = None) -> Dict:
        """
        分析趋势
        
        Args:
            periods: 分析期数，默认使用配置值
            
        Returns:
            趋势分析结果
        """
        if not self.data:
            raise ValueError("请先调用load_data()加载数据")
            
        periods = periods or self.config['analysis_periods']
        recent = self.data[-periods:]
        
        # 计算统计值
        front_sums = [d['front_sum'] for d in recent]
        back_sums = [d['back_sum'] for d in recent]
        middles = [d['middle'] for d in recent]
        
        front_avg = sum(front_sums) / len(front_sums)
        back_avg = sum(back_sums) / len(back_sums)
        middle_avg = sum(middles) / len(middles)
        
        front_std = self._std_dev(front_sums)
        back_std = self._std_dev(back_sums)
        
        # 分析趋势方向
        last_5_front = front_sums[-5:]
        last_5_back = back_sums[-5:]
        front_trend = "上升" if last_5_front[-1] > sum(last_5_front)/5 else "下降"
        back_trend = "上升" if last_5_back[-1] > sum(last_5_back)/5 else "下降"
        
        # 统计冷热号
        all_front = []
        all_back = []
        for d in recent:
            all_front.extend(d['front'])
            all_back.extend(d['back'])
        
        front_counter = Counter(all_front)
        back_counter = Counter(all_back)
        
        hot_front = [n for n, c in front_counter.most_common(10)]
        cold_front = [n for n in range(1, 36) if n not in [x[0] for x in front_counter.most_common(20)]]
        hot_back = [n for n, c in back_counter.most_common(5)]
        cold_back = [n for n in range(1, 13) if n not in [x[0] for x in back_counter.most_common(8)]]
        
        return {
            'front_avg': front_avg,
            'front_std': front_std,
            'back_avg': back_avg,
            'back_std': back_std,
            'middle_avg': middle_avg,
            'front_trend': front_trend,
            'back_trend': back_trend,
            'hot_front': hot_front,
            'cold_front': cold_front[:5],
            'hot_back': hot_back,
            'cold_back': cold_back[:3],
            'latest_front_sum': last_5_front[-1],
            'latest_back_sum': last_5_back[-1],
            'total_periods': len(self.data)
        }
    
    def generate_numbers(self, count: int = 10) -> List[Dict]:
        """
        生成号码
        
        Args:
            count: 生成组数
            
        Returns:
            生成的号码列表
        """
        if not self.data:
            raise ValueError("请先调用load_data()加载数据")
            
        analysis = self.analyze_trend()
        results = []
        
        for _ in range(count):
            result = self._generate_single_set(analysis)
            results.append(result)
            
        return results
    
    def _generate_single_set(self, analysis: Dict) -> Dict:
        """生成单组号码"""
        config = self.config
        
        # 根据趋势确定目标和值
        if analysis['front_trend'] == "上升":
            target_front_sum = random.gauss(
                analysis['front_avg'] + analysis['front_std'] * config['std_multiplier'],
                analysis['front_std'] * 0.5
            )
        else:
            target_front_sum = random.gauss(
                analysis['front_avg'] - analysis['front_std'] * config['std_multiplier'],
                analysis['front_std'] * 0.5
            )
        
        if analysis['back_trend'] == "上升":
            target_back_sum = random.gauss(
                analysis['back_avg'] + analysis['back_std'] * config['std_multiplier'],
                analysis['back_std'] * 0.5
            )
        else:
            target_back_sum = random.gauss(
                analysis['back_avg'] - analysis['back_std'] * config['std_multiplier'],
                analysis['back_std'] * 0.5
            )
        
        # 约束范围
        target_front_sum = max(50, min(140, target_front_sum))
        target_back_sum = max(5, min(20, target_back_sum))
        
        # 生成前区号码
        front_nums = self._generate_front_numbers(
            target_front_sum, 
            analysis['hot_front'],
            config['front_sum_tolerance']
        )
        
        # 生成后区号码
        back_nums = self._generate_back_numbers(
            target_back_sum,
            analysis['hot_back'],
            config['back_sum_tolerance']
        )
        
        front_sum = sum(front_nums)
        back_sum = sum(back_nums)
        middle = (front_sum + back_sum) / 2
        
        return {
            'front': front_nums,
            'back': back_nums,
            'front_sum': front_sum,
            'back_sum': back_sum,
            'middle': round(middle, 2),
            'front_position': "中轨上方" if front_sum > analysis['front_avg'] else "中轨下方",
            'back_position': "中轨上方" if back_sum > analysis['back_avg'] else "中轨下方"
        }
    
    def _generate_front_numbers(self, target_sum: float, hot_numbers: List[int], tolerance: int) -> List[int]:
        """生成前区号码"""
        front_nums = []
        attempts = 0
        max_attempts = 1000
        
        while len(front_nums) < 5 and attempts < max_attempts:
            attempts += 1
            # 混合策略: 70%概率从热号选, 30%概率随机
            if random.random() < self.config['hot_number_ratio'] and hot_numbers:
                candidate = random.choice(hot_numbers)
            else:
                candidate = random.randint(1, 35)
            
            if candidate not in front_nums:
                front_nums.append(candidate)
                
                if len(front_nums) == 5:
                    current_sum = sum(front_nums)
                    if abs(current_sum - target_sum) > tolerance:
                        front_nums = []
        
        if len(front_nums) < 5:
            front_nums = sorted(random.sample(range(1, 36), 5))
        else:
            front_nums = sorted(front_nums)
        
        return front_nums
    
    def _generate_back_numbers(self, target_sum: float, hot_numbers: List[int], tolerance: int) -> List[int]:
        """生成后区号码"""
        back_nums = []
        attempts = 0
        max_attempts = 1000
        
        while len(back_nums) < 2 and attempts < max_attempts:
            attempts += 1
            if random.random() < self.config['hot_number_ratio'] and hot_numbers:
                candidate = random.choice(hot_numbers)
            else:
                candidate = random.randint(1, 12)
            
            if candidate not in back_nums:
                back_nums.append(candidate)
                
                if len(back_nums) == 2:
                    current_sum = sum(back_nums)
                    if abs(current_sum - target_sum) > tolerance:
                        back_nums = []
        
        if len(back_nums) < 2:
            back_nums = sorted(random.sample(range(1, 13), 2))
        else:
            back_nums = sorted(back_nums)
        
        return back_nums
    
    @staticmethod
    def _std_dev(values: List[float]) -> float:
        """计算标准差"""
        mean = sum(values) / len(values)
        return (sum((x - mean) ** 2 for x in values) / len(values)) ** 0.5
    
    def print_analysis(self, analysis: Dict) -> None:
        """打印分析结果"""
        print("="*60)
        print("超级大乐透 布林线趋势分析")
        print("="*60)
        print(f"\n基于最近{self.config['analysis_periods']}期数据分析:")
        print(f"前区和 均值: {analysis['front_avg']:.2f}, 标准差: {analysis['front_std']:.2f}")
        print(f"后区和 均值: {analysis['back_avg']:.2f}, 标准差: {analysis['back_std']:.2f}")
        print(f"中轨 均值: {analysis['middle_avg']:.2f}")
        
        print(f"\n最近5期趋势:")
        print(f"  前区和趋势: {analysis['front_trend']} (最新: {analysis['latest_front_sum']})")
        print(f"  后区和趋势: {analysis['back_trend']} (最新: {analysis['latest_back_sum']})")
        
        print(f"\n最近{self.config['analysis_periods']}期冷热号分析:")
        print(f"  前区热号: {analysis['hot_front']}")
        print(f"  前区冷号: {analysis['cold_front']}")
        print(f"  后区热号: {analysis['hot_back']}")
        print(f"  后区冷号: {analysis['cold_back']}")
    
    def print_generated_numbers(self, results: List[Dict]) -> None:
        """打印生成的号码"""
        print("\n" + "="*60)
        print("🎲 生成10组符合布林线走势的号码")
        print("="*60)
        
        for i, result in enumerate(results, 1):
            front_str = ' '.join([f"{n:02d}" for n in result['front']])
            back_str = ' '.join([f"{n:02d}" for n in result['back']])
            
            print(f"\n第{i:02d}组:")
            print(f"  前区: {front_str}  |  后区: {back_str}")
            print(f"  前区和: {result['front_sum']:3d} ({result['front_position']})  |  "
                  f"后区和: {result['back_sum']:2d} ({result['back_position']})  |  "
                  f"中轨: {result['middle']:.1f}")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='超级大乐透布林线分析策略')
    parser.add_argument('--data', required=True, help='历史数据文件路径')
    parser.add_argument('--generate', type=int, help='生成号码组数')
    parser.add_argument('--periods', type=int, default=50, help='分析期数')
    parser.add_argument('--output', help='输出文件路径')
    
    args = parser.parse_args()
    
    # 初始化策略
    strategy = DLTBollingerStrategy(args.data, {
        'analysis_periods': args.periods
    })
    
    # 加载数据
    print("正在加载数据...")
    strategy.load_data()
    print(f"✅ 已加载 {len(strategy.data)} 期历史数据")
    
    # 分析趋势
    analysis = strategy.analyze_trend()
    strategy.print_analysis(analysis)
    
    # 生成号码
    if args.generate:
        results = strategy.generate_numbers(args.generate)
        strategy.print_generated_numbers(results)
        
        # 保存结果
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                json.dump(results, f, ensure_ascii=False, indent=2)
            print(f"\n✅ 结果已保存到: {args.output}")


if __name__ == '__main__':
    main()
