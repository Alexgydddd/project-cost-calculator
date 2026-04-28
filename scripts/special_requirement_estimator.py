#!/usr/bin/env python3
"""
特殊定制需求成本估算器
用于估算产品货架外的定制化需求的人力投入和成本
"""

import re
from typing import Dict, List, Tuple
from dataclasses import dataclass


@dataclass
class ManpowerEstimate:
    """人力估算结果"""
    pm: float  # 项目经理（人月）
    ml: float  # 模型研究（人月）
    se: float  # 软件工程（人月）
    qa: float  # 软件测试（人月）

    @property
    def total_months(self) -> float:
        """总人月"""
        return self.pm + self.ml + self.se + self.qa

    @property
    def cost(self) -> float:
        """总成本（K CNY）"""
        return self.total_months * 50  # 5万/人月


class SpecialRequirementEstimator:
    """特殊需求估算器"""

    def __init__(self):
        # 人力单价（K CNY/人月）
        self.cost_per_month = 50

        # 关键词到角色的映射
        self.role_keywords = {
            "pm": [
                "项目管理", "需求分析", "进度", "协调", "沟通",
                "规划", "里程碑", "团队管理", "客户沟通"
            ],
            "ml": [
                "算法", "模型", "训练", "调优", "神经网络",
                "深度学习", "机器学习", "AI", "数据标注",
                "模型评估", "特征工程"
            ],
            "se": [
                "开发", "代码", "集成", "接口", "SDK",
                "API", "功能", "模块", "优化", "重构",
                "部署", "调试"
            ],
            "qa": [
                "测试", "验证", "质量", "用例", "Bug",
                "回归测试", "性能测试", "兼容性", "验收"
            ]
        }

        # 复杂度系数
        self.complexity_multipliers = {
            "low": 0.7,
            "medium": 1.0,
            "high": 1.5,
            "very_high": 2.0
        }

        # 技术领域基准估算（人月）
        self.domain_baseline = {
            "dms": {"pm": 1, "ml": 3, "se": 6, "qa": 1.5},
            "oms": {"pm": 1, "ml": 2, "se": 4, "qa": 1},
            "sentinel": {"pm": 1, "ml": 4, "se": 8, "qa": 2},
            "health": {"pm": 1, "ml": 3, "se": 5, "qa": 1.5},
            "gesture": {"pm": 1, "ml": 3, "se": 5, "qa": 1.5},
            "avatar": {"pm": 1.5, "ml": 2, "se": 6, "qa": 2},
            "agent": {"pm": 1.5, "ml": 4, "se": 6, "qa": 2},
            "face_id": {"pm": 0.5, "ml": 2, "se": 3, "qa": 0.8},
            "custom": {"pm": 2, "ml": 4, "se": 8, "qa": 2.5}
        }

    def analyze_requirement(self, description: str) -> Dict:
        """
        分析需求描述

        Args:
            description: 需求描述

        Returns:
            分析结果字典
        """
        # 转换为小写进行分析
        text_lower = description.lower()

        # 识别技术领域
        domain = self._identify_domain(description)

        # 识别复杂度
        complexity = self._assess_complexity(description)

        # 提取关键词
        keywords = self._extract_keywords(description)

        return {
            "domain": domain,
            "complexity": complexity,
            "keywords": keywords,
            "has_model_requirement": any(kw in text_lower for kw in self.role_keywords["ml"]),
            "has_development_requirement": any(kw in text_lower for kw in self.role_keywords["se"]),
            "has_test_requirement": any(kw in text_lower for kw in self.role_keywords["qa"])
        }

    def _identify_domain(self, description: str) -> str:
        """识别技术领域"""
        text = description.lower()

        domain_keywords = {
            "dms": ["驾驶员", "dms", "疲劳", "分心", "face id"],
            "oms": ["乘员", "oms", "车内", "乘客"],
            "sentinel": ["哨兵", "sentinel", "车外", "周边", "安防"],
            "health": ["健康", "心率", "呼吸", "血氧", "medical"],
            "gesture": ["手势", "gesture", "隔空"],
            "avatar": ["数字人", "avatar", "虚拟伴侣", "3d"],
            "agent": ["agent", "智能", "对话", "问答"],
            "face_id": ["人脸", "face", "识别", "开门"]
        }

        max_matches = 0
        identified_domain = "custom"

        for domain, keywords in domain_keywords.items():
            matches = sum(1 for kw in keywords if kw in text)
            if matches > max_matches:
                max_matches = matches
                identified_domain = domain

        return identified_domain

    def _assess_complexity(self, description: str) -> str:
        """评估复杂度"""
        text = description.lower()

        # 高复杂度关键词
        high_complexity = [
            "全新", "从零", "创新", "突破", "多模态",
            "实时", "高精度", "大规模", "分布式", "复杂"
        ]

        # 低复杂度关键词
        low_complexity = [
            "简单", "基础", "标准", "常规", "优化",
            "改进", "调整", "小幅", "轻量"
        ]

        high_count = sum(1 for kw in high_complexity if kw in text)
        low_count = sum(1 for kw in low_complexity if kw in text)

        if high_count >= 2 or (high_count == 1 and low_count == 0):
            return "high"
        elif high_count == 1:
            return "medium"
        elif low_count >= 2:
            return "low"
        else:
            return "medium"

    def _extract_keywords(self, description: str) -> List[str]:
        """提取关键词"""
        found_keywords = []

        for role, keywords in self.role_keywords.items():
            for kw in keywords:
                if kw in description.lower():
                    found_keywords.append(f"{role}:{kw}")

        return found_keywords

    def estimate_manpower(self, analysis: Dict, custom_input: Dict = None) -> ManpowerEstimate:
        """
        估算人力投入

        Args:
            analysis: 需求分析结果
            custom_input: 用户自定义输入（可选）

        Returns:
            人力估算结果
        """
        # 如果有用户自定义输入，直接使用
        if custom_input:
            return ManpowerEstimate(
                pm=custom_input.get("pm", 0),
                ml=custom_input.get("ml", 0),
                se=custom_input.get("se", 0),
                qa=custom_input.get("qa", 0)
            )

        # 基于领域基准估算
        domain = analysis["domain"]
        baseline = self.domain_baseline.get(domain, self.domain_baseline["custom"])

        # 应用复杂度系数
        multiplier = self.complexity_multipliers.get(analysis["complexity"], 1.0)

        # 根据关键词调整
        pm_months = baseline["pm"] * multiplier
        ml_months = baseline["ml"] * multiplier
        se_months = baseline["se"] * multiplier
        qa_months = baseline["qa"] * multiplier

        # 如果没有模型需求，减少ML人力
        if not analysis.get("has_model_requirement"):
            ml_months *= 0.3

        # 如果没有测试需求，减少QA人力
        if not analysis.get("has_test_requirement"):
            qa_months *= 0.5

        return ManpowerEstimate(
            pm=round(pm_months, 1),
            ml=round(ml_months, 1),
            se=round(se_months, 1),
            qa=round(qa_months, 1)
        )

    def generate_web_search_queries(self, description: str, analysis: Dict) -> List[str]:
        """
        生成网络搜索查询

        Args:
            description: 需求描述
            analysis: 需求分析结果

        Returns:
            搜索查询列表
        """
        domain = analysis["domain"]
        complexity = analysis["complexity"]

        queries = [
            f"{description} 人力投入 估算",
            f"{domain} 项目开发周期 人月",
            f"汽车智能座舱 {description} 研发成本"
        ]

        # 根据复杂度添加更多查询
        if complexity in ["high", "very_high"]:
            queries.append(f"复杂 {description} 项目团队配置")
            queries.append(f"{domain} 高难度项目 人力估算")

        return queries

    def format_estimate_report(self, description: str, estimate: ManpowerEstimate,
                               analysis: Dict = None) -> str:
        """
        格式化估算报告

        Args:
            description: 需求描述
            estimate: 人力估算结果
            analysis: 需求分析结果（可选）

        Returns:
            格式化的报告
        """
        report = f"""
# 特殊定制需求成本估算

## 需求描述
{description}
"""

        if analysis:
            report += f"""
## 需求分析
- **技术领域**: {analysis['domain'].upper()}
- **复杂度**: {analysis['complexity'].upper()}
- **关键词**: {', '.join(analysis['keywords']) if analysis['keywords'] else '无'}
"""

        report += f"""
## 人力投入估算（单位：人月）

| 角色 | 人月 | 说明 |
|------|------|------|
| 项目经理（PM） | {estimate.pm} | 项目管理、需求分析、进度控制 |
| 模型研究（ML） | {estimate.ml} | 算法研究、模型训练、调优 |
| 软件工程（SE） | {estimate.se} | 代码开发、集成调试 |
| 软件测试（QA） | {estimate.qa} | 测试用例设计、功能验证 |
| **合计** | **{estimate.total_months}** | - |

## 成本计算

```
总人月 = {estimate.pm} + {estimate.ml} + {estimate.se} + {estimate.qa} = {estimate.total_months} 人月
特殊需求成本 = {estimate.total_months} × 50,000 CNY/人月 = {estimate.cost} K CNY
```

**特殊需求总成本: {estimate.cost} K CNY ({estimate.cost/10:.1f} 万元)**

---

*注：以上估算是基于需求描述的初步评估，实际成本可能需要根据详细需求进一步调整。*
"""
        return report


def main():
    """主函数 - 交互式估算"""
    estimator = SpecialRequirementEstimator()

    print("=== 特殊定制需求成本估算器 ===\n")

    # 输入需求描述
    description = input("请描述特殊定制化需求：")

    if not description.strip():
        print("需求描述不能为空！")
        return

    # 分析需求
    analysis = estimator.analyze_requirement(description)

    print(f"\n需求分析结果：")
    print(f"- 技术领域: {analysis['domain'].upper()}")
    print(f"- 复杂度: {analysis['complexity'].upper()}")

    # 询问是否使用自定义输入
    use_custom = input("\n是否使用自定义人力输入？(y/n): ").lower()

    custom_input = None
    if use_custom == 'y':
        print("\n请输入各角色的预估人月数（直接回车跳过）：")
        custom_input = {}
        pm = input("项目经理（PM）人月: ")
        if pm:
            custom_input["pm"] = float(pm)
        ml = input("模型研究（ML）人月: ")
        if ml:
            custom_input["ml"] = float(ml)
        se = input("软件工程（SE）人月: ")
        if se:
            custom_input["se"] = float(se)
        qa = input("软件测试（QA）人月: ")
        if qa:
            custom_input["qa"] = float(qa)

    # 估算人力
    estimate = estimator.estimate_manpower(analysis, custom_input)

    # 生成报告
    report = estimator.format_estimate_report(description, estimate, analysis)

    print("\n" + "="*50)
    print(report)
    print("="*50)

    # 生成搜索查询
    queries = estimator.generate_web_search_queries(description, analysis)
    print("\n建议的搜索查询（用于验证估算）：")
    for i, query in enumerate(queries, 1):
        print(f"{i}. {query}")

    # 保存报告
    filename = "特殊需求成本估算.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"\n报告已保存至: {filename}")


if __name__ == "__main__":
    main()
