#!/usr/bin/env python3
"""
报告生成器脚本
生成正式的项目成本核算报告
"""

import json
from datetime import datetime
from typing import Dict, List
import os


class ReportGenerator:
    """报告生成器类"""

    def __init__(self):
        self.report_templates = {
            "detailed": "详细报告模板",
            "summary": "摘要报告模板",
            "excel": "Excel格式数据"
        }

    def generate_detailed_report(self, project_data: Dict) -> str:
        """
        生成详细成本报告

        Args:
            project_data: 项目数据字典

        Returns:
            格式化的报告文本
        """
        report = f"""# {project_data.get('project_name', '未命名项目')} - 成本核算报告

**报告编号**: {project_data.get('report_id', 'N/A')}
**生成日期**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**项目负责人**: {project_data.get('manager', '待定')}
**版本**: {project_data.get('version', 'v1.0')}

---

## 一、项目概况

### 1.1 基本信息
| 项目名称 | {project_data.get('project_name', '-')} |
|---------|---------|
| 客户名称 | {project_data.get('customer', '-')} |
| 项目类型 | {project_data.get('project_type', '-')} |
| 产品类型 | {project_data.get('product_type', '-')} |
| 预计交付时间 | {project_data.get('delivery_date', '-')} |
| 项目周期 | {project_data.get('duration', '-')} |

### 1.2 产品配置
{self._format_product_list(project_data.get('products', []))}

---

## 二、成本明细

### 2.1 产品基线成本
| 产品名称 | 类型 | 成本(K CNY) | 说明 |
|---------|-----|-----------|------|
{self._format_cost_table(project_data.get('product_costs', []))}

**小计**: **{project_data.get('base_cost', 0)} K CNY**

### 2.2 增项成本

#### 固定增项
| 增项名称 | 成本(K CNY) | 说明 |
|---------|-----------|------|
{self._format_premium_table(project_data.get('fixed_premiums', []))}

**小计**: **{project_data.get('fixed_premium_total', 0)} K CNY**

#### 比例增项
| 增项名称 | 比例 | 成本(K CNY) | 计算基数 |
|---------|-----|-----------|---------|
{self._format_ratio_table(project_data.get('ratio_premiums', []), project_data.get('base_cost', 0))}

**小计**: **{project_data.get('ratio_premium_total', 0)} K CNY**

### 2.3 外采成本
| 项目 | 成本(K CNY) | 备注 |
|------|-----------|------|
{self._format_external_table(project_data.get('external_costs', {}))}

**小计**: **{project_data.get('external_cost_total', 0)} K CNY**

---

## 三、成本汇总

| 成本类别 | 金额(K CNY) | 占比 |
|---------|-----------|------|
| 产品基线成本 | {project_data.get('base_cost', 0)} | {self._calculate_percentage(project_data.get('base_cost', 0), project_data.get('total_cost', 1))}% |
| 固定增项成本 | {project_data.get('fixed_premium_total', 0)} | {self._calculate_percentage(project_data.get('fixed_premium_total', 0), project_data.get('total_cost', 1))}% |
| 比例增项成本 | {project_data.get('ratio_premium_total', 0)} | {self._calculate_percentage(project_data.get('ratio_premium_total', 0), project_data.get('total_cost', 1))}% |
| 外采成本 | {project_data.get('external_cost_total', 0)} | {self._calculate_percentage(project_data.get('external_cost_total', 0), project_data.get('total_cost', 1))}% |
| **项目总成本** | **{project_data.get('total_cost', 0)}** | **100%** |

---

## 四、报价分析

### 4.1 报价信息
| 项目 | 金额(K CNY) |
|------|-----------|
| 项目总成本 | {project_data.get('total_cost', 0)} |
| {project_data.get('profit_type', '净利率')}要求 | {project_data.get('profit_margin', 0)}% |
| 项目报价 | **{project_data.get('quote', 0)}** |
| 预期利润 | **{project_data.get('profit', 0)}** |

### 4.2 成本分析
{self._generate_cost_analysis(project_data)}

---

## 五、风险评估

### 5.1 成本风险
{self._generate_cost_risks(project_data)}

### 5.2 建议
{self._generate_recommendations(project_data)}

---

## 六、审批流程

| 审批节点 | 审批人 | 审批状态 | 备注 |
|---------|-------|---------|------|
| 项目经理 | {project_data.get('manager', '待定')} | ⏳ 待审批 | |
| 技术负责人 | 待定 | ⏳ 待审批 | |
| 财务负责人 | 待定 | ⏳ 待审批 | |
| 总经理 | 待定 | ⏳ 待审批 | |

---

**报告生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**报告有效期**: 30天
"""
        return report

    def generate_summary_report(self, project_data: Dict) -> str:
        """
        生成摘要报告

        Args:
            project_data: 项目数据字典

        Returns:
            格式化的摘要报告
        """
        report = f"""# {project_data.get('project_name', '未命名项目')} - 成本核算摘要

**项目类型**: {project_data.get('project_type', '-')} | **产品类型**: {project_data.get('product_type', '-')}

## 成本概览
- **产品基线成本**: {project_data.get('base_cost', 0)} K CNY
- **增项成本**: {project_data.get('premium_total', 0)} K CNY
- **外采成本**: {project_data.get('external_cost_total', 0)} K CNY
- **项目总成本**: {project_data.get('total_cost', 0)} K CNY

## 报价信息
- **项目报价**: {project_data.get('quote', 0)} K CNY
- **预期利润**: {project_data.get('profit', 0)} K CNY
- **利润率**: {project_data.get('profit_margin', 0)}%

## 主要产品
{self._format_product_list_summary(project_data.get('products', []))}

---
*生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
        return report

    def generate_excel_data(self, project_data: Dict) -> Dict:
        """
        生成Excel格式的数据结构

        Args:
            project_data: 项目数据字典

        Returns:
            Excel数据字典
        """
        return {
            "summary": {
                "项目名称": [project_data.get('project_name', '')],
                "客户名称": [project_data.get('customer', '')],
                "项目类型": [project_data.get('project_type', '')],
                "产品类型": [project_data.get('product_type', '')],
                "预计交付时间": [project_data.get('delivery_date', '')],
                "产品基线成本": [project_data.get('base_cost', 0)],
                "固定增项成本": [project_data.get('fixed_premium_total', 0)],
                "比例增项成本": [project_data.get('ratio_premium_total', 0)],
                "外采成本": [project_data.get('external_cost_total', 0)],
                "项目总成本": [project_data.get('total_cost', 0)],
                "利润率": [project_data.get('profit_margin', 0)],
                "项目报价": [project_data.get('quote', 0)],
                "预期利润": [project_data.get('profit', 0)]
            },
            "products": project_data.get('product_costs', []),
            "premiums": project_data.get('fixed_premiums', []),
            "external": project_data.get('external_costs', {})
        }

    def _format_product_list(self, products: List[Dict]) -> str:
        """格式化产品列表"""
        if not products:
            return "无产品配置"

        lines = []
        for product in products:
            lines.append(f"- **{product.get('name', '')}** ({product.get('type', '')})")
            lines.append(f"  - 描述: {product.get('description', '')}")
            lines.append(f"  - 成本: {product.get('cost', 0)} K CNY")
        return "\n".join(lines)

    def _format_product_list_summary(self, products: List[Dict]) -> str:
        """格式化产品列表摘要"""
        if not products:
            return "无产品配置"

        return ", ".join([f"{p.get('name', '')} ({p.get('cost', 0)}K)" for p in products])

    def _format_cost_table(self, costs: List[Dict]) -> str:
        """格式化成本表格"""
        if not costs:
            return "| - | - | - | - |"

        lines = []
        for cost in costs:
            lines.append(f"| {cost.get('name', '')} | {cost.get('type', '')} | {cost.get('cost', 0)} | {cost.get('description', '')} |")
        return "\n".join(lines)

    def _format_premium_table(self, premiums: List[Dict]) -> str:
        """格式化增项表格"""
        if not premiums:
            return "| - | - | - |"

        lines = []
        for premium in premiums:
            lines.append(f"| {premium.get('name', '')} | {premium.get('cost', 0)} | {premium.get('description', '')} |")
        return "\n".join(lines)

    def _format_ratio_table(self, ratios: List[Dict], base_cost: float) -> str:
        """格式化比例增项表格"""
        if not ratios:
            return "| - | - | - | - |"

        lines = []
        for ratio in ratios:
            ratio_value = ratio.get('ratio', 0)
            cost = base_cost * ratio_value
            lines.append(f"| {ratio.get('name', '')} | {ratio_value*100:.0f}% | {cost:.1f} | {base_cost} |")
        return "\n".join(lines)

    def _format_external_table(self, external: Dict) -> str:
        """格式化外采成本表格"""
        if not external:
            return "| - | - | - |"

        lines = []
        for name, cost in external.items():
            lines.append(f"| {name} | {cost} | - |")
        return "\n".join(lines)

    def _calculate_percentage(self, numerator: float, denominator: float) -> float:
        """计算百分比"""
        if denominator == 0:
            return 0
        return round(numerator / denominator * 100, 1)

    def _generate_cost_analysis(self, project_data: Dict) -> str:
        """生成成本分析"""
        total_cost = project_data.get('total_cost', 0)
        base_cost = project_data.get('base_cost', 0)
        premium_total = project_data.get('premium_total', 0)
        external_cost = project_data.get('external_cost_total', 0)

        analysis = []

        # 基线成本分析
        if total_cost > 0:
            base_ratio = self._calculate_percentage(base_cost, total_cost)
            analysis.append(f"- 产品基线成本占比 {base_ratio}%，")

            # 增项成本分析
            premium_ratio = self._calculate_percentage(premium_total, total_cost)
            analysis.append(f"增项成本占比 {premium_ratio}%。")

            # 外采成本分析
            external_ratio = self._calculate_percentage(external_cost, total_cost)
            analysis.append(f"- 外采成本占比 {external_ratio}%。")

            # 风险提示
            if premium_ratio > 30:
                analysis.append("- **风险提示**: 增项成本占比较高，建议重新评估增项必要性。")

            if external_ratio > 50:
                analysis.append("- **风险提示**: 外采成本占比较高，需重点关注供应链风险。")

        return "\n".join(analysis)

    def _generate_cost_risks(self, project_data: Dict) -> str:
        """生成成本风险"""
        risks = []

        # 增项风险
        fixed_count = len(project_data.get('fixed_premiums', []))
        ratio_count = len(project_data.get('ratio_premiums', []))

        if fixed_count > 5:
            risks.append("- 固定增项较多，可能导致项目范围蔓延")

        if ratio_count > 3:
            risks.append("- 比例增项较多，成本控制难度大")

        # 外采风险
        external_cost = project_data.get('external_cost_total', 0)
        if external_cost > 0:
            risks.append("- 存在外采成本，需关注供应链风险和交付风险")

        # 周期风险
        duration = project_data.get('duration', '')
        if '月' in duration and int(duration.split(' ')[0]) > 6:
            risks.append("- 项目周期超过6个月，人力成本风险较高")

        if not risks:
            risks.append("- 当前无明显成本风险")

        return "\n".join(risks)

    def _generate_recommendations(self, project_data: Dict) -> str:
        """生成建议"""
        recommendations = []

        # 项目类型建议
        project_type = project_data.get('project_type', '')
        if '软硬一体' in project_type:
            recommendations.append("- 软硬一体项目：建议建立供应链管理机制")
        else:
            recommendations.append("- 纯软件项目：重点关注软件质量和技术风险")

        # 交付建议
        delivery_date = project_data.get('delivery_date', '')
        if delivery_date:
            recommendations.append(f"- 预计交付时间: {delivery_date}，建议提前规划资源")

        # 利润建议
        profit_margin = project_data.get('profit_margin', 0)
        if profit_margin < 15:
            recommendations.append("- **注意**: 利润率低于标准，建议重新评估或向管理层报备")

        return "\n".join(recommendations)

    def save_report(self, report: str, filename: str, format_type: str = "markdown"):
        """
        保存报告到文件

        Args:
            report: 报告内容
            filename: 文件名
            format_type: 文件格式
        """
        # 确保目录存在
        os.makedirs(os.path.dirname(filename) if os.path.dirname(filename) else ".", exist_ok=True)

        if format_type == "markdown":
            if not filename.endswith('.md'):
                filename += '.md'
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(report)
        elif format_type == "json":
            if not filename.endswith('.json'):
                filename += '.json'
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(report, f, ensure_ascii=False, indent=2)

        print(f"报告已保存至: {filename}")


def main():
    """主函数"""
    generator = ReportGenerator()

    # 示例项目数据
    example_project = {
        "report_id": "COST-2026-001",
        "project_name": "示例项目 - 全功能DMS",
        "customer": "示例客户",
        "manager": "项目经理",
        "version": "v1.0",
        "project_type": "软硬一体项目",
        "product_type": "成熟产品",
        "delivery_date": "2026-06-30",
        "duration": "6个月",
        "products": [
            {
                "name": "全功能DMS",
                "type": "成熟产品",
                "description": "DMS全功能，包含：驾驶员疲劳/分心/注视区域/抽烟/喝水/打电话/驾驶员离岗/face id/驾驶员属性功能",
                "cost": 250
            }
        ],
        "product_costs": [
            {"name": "全功能DMS", "type": "成熟产品", "cost": 250, "description": "驾驶员监控系统全功能"}
        ],
        "base_cost": 250,
        "fixed_premiums": [
            {"name": "新SOC适配", "cost": 75, "description": "新型芯片平台适配"}
        ],
        "fixed_premium_total": 75,
        "ratio_premiums": [
            {"name": "ASPICE L1", "ratio": 0.10}
        ],
        "ratio_premium_total": 25,
        "premium_total": 100,
        "external_costs": {
            "台架": 50,
            "零件": 30
        },
        "external_cost_total": 80,
        "total_cost": 430,
        "profit_type": "毛利",
        "profit_margin": 15,
        "quote": 506,
        "profit": 76
    }

    # 生成报告
    print("=== 报告生成器 ===")
    print("1. 生成详细报告")
    print("2. 生成摘要报告")
    print("3. 生成Excel数据")
    print("0. 退出")

    choice = input("请选择操作: ")

    if choice == "1":
        report = generator.generate_detailed_report(example_project)
        print(report)
        filename = input("\n输入保存文件名 (直接回车跳过): ")
        if filename:
            generator.save_report(report, filename)

    elif choice == "2":
        report = generator.generate_summary_report(example_project)
        print(report)
        filename = input("\n输入保存文件名 (直接回车跳过): ")
        if filename:
            generator.save_report(report, filename)

    elif choice == "3":
        data = generator.generate_excel_data(example_project)
        generator.save_report(data, "excel_data", "json")
        print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()