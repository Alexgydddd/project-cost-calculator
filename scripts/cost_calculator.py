#!/usr/bin/env python3
"""
项目成本计算器核心脚本
用于计算汽车座舱产品项目的研发成本
"""

import json
from typing import Dict, List, Tuple
from special_requirement_estimator import SpecialRequirementEstimator, ManpowerEstimate


class CostCalculator:
    """成本计算器类"""

    def __init__(self):
        # 初始化特殊需求估算器
        self.special_estimator = SpecialRequirementEstimator()

        # 产品基线成本
        self.product_baseline = {
            "全功能DMS": {"mature": 250, "new": 500},
            "简易版DMS": {"mature": 150, "new": 500},
            "ENCAP版DMS": {"mature": 250, "new": 500},
            "DOMS": {"mature": 250, "new": 500},
            "基础检测OMS": {"mature": 250, "new": 500},
            "ENCAP版OMS": {"mature": 250, "new": 500},
            "哨兵1.0": {"mature": 250, "new": 500},
            "哨兵1.0 Pro": {"mature": 250, "new": 500},
            "哨兵2.0": {"mature": 250, "new": 500},
            "健康检测SDK": {"mature": 250, "new": 500},
            "大医API": {"mature": 100, "new": 150},
            "失能1.0（标配）": {"mature": 0, "new": 0},  # 可Demo，特殊处理
            "失能1.0（升级）": {"mature": 0, "new": 0},  # 可Demo，特殊处理
            "失能2.0": {"mature": 0, "new": 500},
            "儿童关怀Agent": {"mature": 0, "new": 0},  # Demo优化中
            "智能寻车Agent": {"mature": 0, "new": 0},  # Demo优化中
            "道路识别Agent": {"mature": 0, "new": 0},  # 规划中
            "智能车控Agent": {"mature": 0, "new": 0},  # 规划中
            "其他Agent": {"mature": 250, "new": 500},
            "3D Gaze SDK": {"mature": 0, "new": 0},  # Demo优化中
            "3D手势": {"mature": 250, "new": 500},
            "虚拟伴侣 avatar 1.0": {"mature": 250, "new": 500},
            "虚拟伴侣 avatar 2.0": {"mature": 250, "new": 500},
            "Face ID舱外": {"mature": 0, "new": 0},  # 可量产
            "Face ID舱内": {"mature": 0, "new": 0},  # 可量产
        }

        # 固定增项成本
        self.fixed_premium = {
            "新SOC适配": 75,
            "右舵适配": 100,
            "T1客户首个项目": 75,
            "非SDK交付 - APK不含UIUE": 100,
            "非SDK交付 - APK UIUE部分": 150,
            "非SDK交付 - Service": 150,
            "长质保期（>3年）": 50,
            "长开发周期（>6个月）": 100,
            "系统投入": 100,
            "供应链投入": 100,
        }

        # 比例增项
        self.ratio_premium = {
            "ASPICE L1": 0.10,
            "ASPICE L2": 0.15,
            "ASPICE L3": 0.20,
            "功能安全（有ASPICE基础）": 0.10,
            "功能安全（无ASPICE基础）": 0.40,
            "信息安全（有ASPICE基础）": 0.20,
            "信息安全（无ASPICE基础）": 0.50,
        }

    def calculate_base_cost(self, products: List[str], product_type: str = "mature") -> float:
        """
        计算产品基线成本

        Args:
            products: 产品列表
            product_type: 产品类型 ("mature" 或 "new")

        Returns:
            基线成本总额
        """
        base_cost = 0
        for product in products:
            if product in self.product_baseline:
                cost = self.product_baseline[product][product_type]
                if cost == 0:
                    # 可Demo或规划中产品特殊处理
                    print(f"警告: {product} 当前不可用，跳过成本计算")
                else:
                    base_cost += cost
        return base_cost

    def calculate_premium_cost(self, fixed_items: List[str], ratio_items: List[str],
                              base_cost: float) -> Tuple[float, float]:
        """
        计算增项成本

        Args:
            fixed_items: 固定增项列表
            ratio_items: 比例增项列表
            base_cost: 基线成本

        Returns:
            (固定增项总额, 比例增项总额)
        """
        fixed_total = sum(self.fixed_premium[item] for item in fixed_items if item in self.fixed_premium)
        ratio_total = base_cost * sum(self.ratio_premium[item] for item in ratio_items if item in self.ratio_premium)
        return fixed_total, ratio_total

    def calculate_total_cost(self, products: List[str], product_type: str,
                           fixed_items: List[str], ratio_items: List[str],
                           external_costs: Dict[str, float],
                           special_requirement_cost: float = 0) -> Dict[str, float]:
        """
        计算项目总成本

        Args:
            products: 产品列表
            product_type: 产品类型
            fixed_items: 固定增项列表
            ratio_items: 比例增项列表
            external_costs: 外采成本字典
            special_requirement_cost: 特殊定制需求成本（K CNY）

        Returns:
            成本计算结果字典
        """
        # 计算基线成本
        base_cost = self.calculate_base_cost(products, product_type)

        # 计算增项成本
        fixed_premium, ratio_premium = self.calculate_premium_cost(fixed_items, ratio_items, base_cost)

        # 计算外采成本
        external_total = sum(external_costs.values())

        # 总成本
        total_cost = base_cost + fixed_premium + ratio_premium + external_total + special_requirement_cost

        return {
            "产品基线成本": base_cost,
            "固定增项成本": fixed_premium,
            "比例增项成本": ratio_premium,
            "外采成本": external_total,
            "特殊需求成本": special_requirement_cost,
            "项目总成本": total_cost
        }

    def estimate_special_requirement(self, description: str, custom_input: Dict = None) -> Dict:
        """
        估算特殊定制需求成本

        Args:
            description: 需求描述
            custom_input: 自定义人力输入（可选）

        Returns:
            包含估算结果和人力详情的字典
        """
        # 分析需求
        analysis = self.special_estimator.analyze_requirement(description)

        # 估算人力
        estimate = self.special_estimator.estimate_manpower(analysis, custom_input)

        # 生成搜索查询
        search_queries = self.special_estimator.generate_web_search_queries(description, analysis)

        return {
            "analysis": analysis,
            "estimate": estimate,
            "cost": estimate.cost,
            "search_queries": search_queries,
            "report": self.special_estimator.format_estimate_report(description, estimate, analysis)
        }

    def calculate_quote(self, total_cost: float, is_hardware_integration: bool) -> Dict[str, float]:
        """
        计算报价

        Args:
            total_cost: 总成本
            is_hardware_integration: 是否为软硬一体项目

        Returns:
            报价结果
        """
        if is_hardware_integration:
            # 软硬一体项目，毛利15%
            profit_margin = 0.15
        else:
            # 纯软件项目，净利率50%
            profit_margin = 0.50

        quote = total_cost / (1 - profit_margin)
        profit = quote - total_cost

        return {
            "项目报价": quote,
            "利润金额": profit,
            "利润率": profit_margin * 100,
            "成本": total_cost
        }

    def generate_report(self, project_name: str, products: List[str], product_type: str,
                       fixed_items: List[str], ratio_items: List[str],
                       external_costs: Dict[str, float], is_hardware: bool,
                       special_requirement_desc: str = None,
                       special_manpower: ManpowerEstimate = None) -> str:
        """
        生成成本报告

        Args:
            project_name: 项目名称
            products: 产品列表
            product_type: 产品类型
            fixed_items: 固定增项列表
            ratio_items: 比例增项列表
            external_costs: 外采成本字典
            is_hardware: 是否为软硬一体项目
            special_requirement_desc: 特殊需求描述（可选）
            special_manpower: 特殊需求人力估算（可选）

        Returns:
            格式化的成本报告
        """
        # 计算特殊需求成本
        special_cost = 0
        if special_manpower:
            special_cost = special_manpower.cost

        # 计算成本
        cost_result = self.calculate_total_cost(
            products, product_type, fixed_items, ratio_items,
            external_costs, special_cost
        )

        # 计算报价
        quote_result = self.calculate_quote(cost_result["项目总成本"], is_hardware)

        # 生成报告
        report = f"""
# {project_name} - 成本核算报告

## 基本信息
- 项目名称: {project_name}
- 产品类型: {"成熟产品" if product_type == "mature" else "新产品"}
- 项目类型: {"软硬一体项目" if is_hardware else "纯软件项目"}

## 成本明细

### 1. 产品基线成本
{chr(10).join(f"- {product}: {self.product_baseline[product][product_type]}K" for product in products if self.product_baseline[product][product_type] > 0)}
**小计: {cost_result["产品基线成本"]}K**

### 2. 增项成本

#### 固定增项
{chr(10).join(f"- {item}: {self.fixed_premium[item]}K" for item in fixed_items if item in self.fixed_premium)}
**小计: {cost_result["固定增项成本"]}K**

#### 比例增项
{chr(10).join(f"- {item}: {cost_result['比例增项成本']/100:.1f}K ({self.ratio_premium[item]*100:.0f}%)" for item in ratio_items if item in self.ratio_premium)}
**小计: {cost_result["比例增项成本"]}K**

### 3. 外采成本
{chr(10).join(f"- {item}: {value}K" for item, value in external_costs.items())}
**小计: {cost_result["外采成本"]}K**
"""

        # 如果有特殊需求，添加特殊需求部分
        if special_manpower and special_manpower.total_months > 0:
            report += f"""
### 4. 特殊定制需求成本

**需求描述**: {special_requirement_desc}

**人力投入（人月）**:
- 项目经理（PM）: {special_manpower.pm} 人月
- 模型研究（ML）: {special_manpower.ml} 人月
- 软件工程（SE）: {special_manpower.se} 人月
- 软件测试（QA）: {special_manpower.qa} 人月
- **合计**: {special_manpower.total_months} 人月

**成本计算**: {special_manpower.total_months} 人月 × 50,000 CNY/人月 = {special_manpower.cost} K CNY
**小计: {special_manpower.cost}K**
"""

        report += f"""
## 成本汇总
- 产品基线成本: {cost_result["产品基线成本"]}K
- 固定增项成本: {cost_result["固定增项成本"]}K
- 比例增项成本: {cost_result["比例增项成本"]}K
- 外采成本: {cost_result["外采成本"]}K
{f'- 特殊需求成本: {cost_result["特殊需求成本"]}K' if special_cost > 0 else ''}
- **项目总成本: {cost_result["项目总成本"]}K**

## 报价信息
- 项目报价: {quote_result["项目报价"]:.1f}K
- 利润金额: {quote_result["利润金额"]:.1f}K
- 利润率: {quote_result["利润率"]:.1f}%

---
*报告生成时间: 2026-04-28*
"""
        return report


def main():
    """主函数 - 交互式成本计算"""
    calculator = CostCalculator()

    print("=== 项目成本计算器 ===")
    project_name = input("请输入项目名称: ")

    # 选择产品
    print("\n可选产品:")
    for i, product in enumerate(calculator.product_baseline.keys(), 1):
        print(f"{i}. {product}")

    selected_products = []
    while True:
        choice = input(f"选择产品(1-{len(calculator.product_baseline)})，输入0结束: ")
        if choice == "0":
            break
        try:
            index = int(choice) - 1
            if 0 <= index < len(calculator.product_baseline):
                product = list(calculator.product_baseline.keys())[index]
                selected_products.append(product)
                print(f"已选择: {product}")
            else:
                print("无效选择")
        except ValueError:
            print("请输入数字")

    # 选择产品类型
    product_type = input("产品类型 (mature/new): ").lower()

    # 选择固定增项
    print("\n固定增项选项:")
    for i, item in enumerate(calculator.fixed_premium.keys(), 1):
        print(f"{i}. {item} ({calculator.fixed_premium[item]}K)")

    fixed_items = []
    while True:
        choice = input(f"选择固定增项(1-{len(calculator.fixed_premium)})，输入0结束: ")
        if choice == "0":
            break
        try:
            index = int(choice) - 1
            if 0 <= index < len(calculator.fixed_premium):
                item = list(calculator.fixed_premium.keys())[index]
                fixed_items.append(item)
                print(f"已选择: {item}")
            else:
                print("无效选择")
        except ValueError:
            print("请输入数字")

    # 选择比例增项
    print("\n比例增项选项:")
    for i, item in enumerate(calculator.ratio_premium.keys(), 1):
        print(f"{i}. {item} ({calculator.ratio_premium[item]*100:.0f}%)")

    ratio_items = []
    while True:
        choice = input(f"选择比例增项(1-{len(calculator.ratio_premium)})，输入0结束: ")
        if choice == "0":
            break
        try:
            index = int(choice) - 1
            if 0 <= index < len(calculator.ratio_premium):
                item = list(calculator.ratio_premium.keys())[index]
                ratio_items.append(item)
                print(f"已选择: {item}")
            else:
                print("无效选择")
        except ValueError:
            print("请输入数字")

    # 输入外采成本
    external_costs = {}
    print("\n外采成本输入:")
    for cost_type in ["台架", "零件", "低值易耗品", "外采算力", "其他"]:
        value = input(f"{cost_type}成本(K，直接回车跳过): ")
        if value:
            try:
                external_costs[cost_type] = float(value)
            except ValueError:
                print("无效数字，跳过")

    # 判断项目类型
    is_hardware = len(external_costs) > 0

    # 特殊定制需求输入
    special_requirement_desc = None
    special_manpower = None

    has_special = input("\n是否有产品货架外的特殊定制需求？(y/n): ").lower()
    if has_special == 'y':
        special_requirement_desc = input("请描述特殊定制化需求: ")

        if special_requirement_desc.strip():
            print("\n正在分析需求并估算人力投入...")

            # 估算特殊需求
            result = calculator.estimate_special_requirement(special_requirement_desc)
            special_manpower = result["estimate"]

            print(f"\n估算结果:")
            print(f"- 技术领域: {result['analysis']['domain'].upper()}")
            print(f"- 复杂度: {result['analysis']['complexity'].upper()}")
            print(f"\n人力投入（人月）:")
            print(f"  - 项目经理（PM）: {special_manpower.pm}")
            print(f"  - 模型研究（ML）: {special_manpower.ml}")
            print(f"  - 软件工程（SE）: {special_manpower.se}")
            print(f"  - 软件测试（QA）: {special_manpower.qa}")
            print(f"  - 合计: {special_manpower.total_months} 人月")
            print(f"\n特殊需求成本: {special_manpower.cost} K CNY ({special_manpower.cost/10:.1f} 万元)")

            # 询问是否使用自定义输入
            use_custom = input("\n是否需要调整人力投入？(y/n): ").lower()
            if use_custom == 'y':
                print("\n请输入各角色的预估人月数（直接回车保持当前值）：")
                custom_input = {}
                pm = input(f"项目经理（PM）人月 [{special_manpower.pm}]: ")
                if pm:
                    custom_input["pm"] = float(pm)
                ml = input(f"模型研究（ML）人月 [{special_manpower.ml}]: ")
                if ml:
                    custom_input["ml"] = float(ml)
                se = input(f"软件工程（SE）人月 [{special_manpower.se}]: ")
                if se:
                    custom_input["se"] = float(se)
                qa = input(f"软件测试（QA）人月 [{special_manpower.qa}]: ")
                if qa:
                    custom_input["qa"] = float(qa)

                if custom_input:
                    special_manpower = calculator.special_estimator.estimate_manpower(
                        result['analysis'], custom_input
                    )
                    print(f"\n更新后特殊需求成本: {special_manpower.cost} K CNY ({special_manpower.cost/10:.1f} 万元)")

    # 生成报告
    report = calculator.generate_report(
        project_name=project_name,
        products=selected_products,
        product_type=product_type,
        fixed_items=fixed_items,
        ratio_items=ratio_items,
        external_costs=external_costs,
        is_hardware=is_hardware,
        special_requirement_desc=special_requirement_desc,
        special_manpower=special_manpower
    )

    print("\n" + "="*50)
    print(report)
    print("="*50)

    # 保存报告
    filename = f"{project_name}_成本报告.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"\n报告已保存至: {filename}")


if __name__ == "__main__":
    main()