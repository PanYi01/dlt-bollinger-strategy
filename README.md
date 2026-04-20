# 超级大乐透布林线分析策略 (DLT Bollinger Strategy)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

基于布林线(Bollinger Bands)技术分析方法的超级大乐透彩票号码预测策略。

## 📊 策略原理

### 布林线定义
- **上轨 (Upper Band)** = 前区5个号码累加和
- **下轨 (Lower Band)** = 后区2个号码累加和
- **中轨 (Middle Band)** = (前区和 + 后区和) / 2

### 核心思想
通过分析历史开奖数据的累加和走势，识别号码分布的统计规律，生成符合当前趋势的号码组合。

## 🚀 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 基础用法

```bash
# 分析历史数据并生成号码
python dlt_strategy.py --data data/dlt_history.csv --generate 10

# 生成可视化图表
python dlt_strategy.py --data data/dlt_history.csv --chart

# 完整分析流程
python dlt_strategy.py --data data/dlt_history.csv --full-analysis
```

### Python API

```python
from dlt_strategy import DLTBollingerStrategy

# 初始化策略
strategy = DLTBollingerStrategy(data_path='data/dlt_history.csv')

# 加载数据
strategy.load_data()

# 分析趋势
analysis = strategy.analyze_trend(periods=50)

# 生成号码
generated_numbers = strategy.generate_numbers(count=10)

# 打印结果
for i, nums in enumerate(generated_numbers, 1):
    print(f"第{i}组: 前区{nums['front']} 后区{nums['back']}")
```

## 📈 策略特点

### 1. 趋势跟随
- 分析最近N期数据，识别前区和、后区和的趋势方向
- 上升趋势偏向高和值，下降趋势偏向低和值

### 2. 热号优先
- 统计近期热号(出现频率高的号码)
- 生成时70%概率选择热号，30%概率随机选择

### 3. 和值约束
- 前区和控制在目标值±15范围内
- 后区和控制在目标值±4范围内
- 确保生成的号码符合统计规律

### 4. 中轨平衡
- 确保生成的号码中轨值接近历史平均值
- 维持号码组合的内在平衡性

## 📊 数据格式

### 输入数据格式 (CSV)
```csv
期号,开奖日期,前区1,前区2,前区3,前区4,前区5,后区1,后区2
2026041,2026-04-18,03,11,15,25,85,02,06
2026040,2026-04-15,05,12,23,34,12,08,09
...
```

### 输出格式
```json
{
  "front": [5, 13, 22, 26, 29],
  "back": [5, 8],
  "front_sum": 95,
  "back_sum": 13,
  "middle": 54.0,
  "front_position": "中轨上方",
  "back_position": "中轨上方"
}
```

## 🔧 配置参数

```python
config = {
    "analysis_periods": 50,      # 分析期数
    "hot_number_ratio": 0.7,     # 热号选择比例
    "front_sum_tolerance": 15,   # 前区和容差
    "back_sum_tolerance": 4,     # 后区和容差
    "std_multiplier": 0.3        # 标准差乘数
}
```

## 📁 项目结构

```
dlt-bollinger-strategy/
├── README.md                 # 项目说明
├── LICENSE                   # 许可证
├── requirements.txt          # 依赖列表
├── dlt_strategy.py          # 核心策略模块
├── data/
│   └── dlt_history.csv      # 历史数据示例
├── examples/
│   ├── basic_usage.py       # 基础用法示例
│   ├── advanced_analysis.py # 高级分析示例
│   └── visualization.py     # 可视化示例
├── tests/
│   └── test_strategy.py     # 单元测试
└── docs/
    ├── algorithm.md         # 算法详解
    └── changelog.md         # 更新日志
```

## 📊 分析示例

### 趋势分析输出
```
============================================================
超级大乐透 布林线趋势分析
============================================================

基于最近50期数据分析:
前区和 均值: 86.98, 标准差: 23.96
后区和 均值: 12.94, 标准差: 4.32
中轨 均值: 49.96

最近5期趋势:
  前区和趋势: 上升 (最新: 139)
  后区和趋势: 下降 (最新: 8)

最近50期冷热号分析:
  前区热号: [9, 5, 13, 26, 3, 4, 23, 12, 10, 29]
  后区热号: [5, 8, 12, 1, 6]
```

### 生成号码示例
```
第01组:
  前区: 10 12 13 19 26  |  后区: 03 05
  前区和:  80 (中轨下方)  |  后区和:  8 (中轨下方)  |  中轨: 44.0

第02组:
  前区: 05 08 23 26 29  |  后区: 06 12
  前区和:  91 (中轨上方)  |  后区和: 18 (中轨上方)  |  中轨: 54.5
```

## ⚠️ 免责声明

**本策略仅供学习和研究使用，不构成任何投注建议。**

- 彩票开奖是随机事件，任何分析方法都无法保证中奖
- 请理性购彩，量力而行
- 未成年人禁止购买彩票

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 [MIT](LICENSE) 许可证。

## 🙏 致谢

- 数据来源: [中国体彩官网](https://www.lottery.gov.cn/)
- 灵感来源: 布林线(Bollinger Bands)技术分析方法

---

**⚠️ 再次提醒：理性购彩，量力而行！**
