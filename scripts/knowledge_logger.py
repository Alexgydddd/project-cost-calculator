#!/usr/bin/env python3
"""
知识记录脚本
用于将成本计算过程中的新知识、规则更新、边缘案例等结构化记录到 knowledge/ 目录
"""

import os
import sys
import argparse
from datetime import datetime
from pathlib import Path


def get_next_number(knowledge_dir: Path) -> int:
    """
    获取下一个知识记录编号

    Args:
        knowledge_dir: knowledge 目录路径

    Returns:
        下一个编号
    """
    if not knowledge_dir.exists():
        return 1

    # 遍历目录中的文件，找到最大编号
    max_num = 0
    for file in knowledge_dir.glob("*.md"):
        # 跳过 README.md 和 TEMPLATE.md
        if file.name in ["README.md", "TEMPLATE.md"]:
            continue

        # 从文件名提取编号
        try:
            num = int(file.name.split("_")[0])
            if num > max_num:
                max_num = num
        except (ValueError, IndexError):
            continue

    return max_num + 1


def sanitize_filename(title: str) -> str:
    """
    将标题转换为合法的文件名

    Args:
        title: 原始标题

    Returns:
        合法的文件名
    """
    # 移除或替换非法字符
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        title = title.replace(char, "_")

    # 替换空格为下划线
    title = title.replace(" ", "_")

    # 限制长度
    if len(title) > 50:
        title = title[:50]

    return title


def generate_knowledge_record(args) -> str:
    """
    生成知识记录内容

    Args:
        args: 命令行参数

    Returns:
        markdown 格式的知识记录内容
    """
    current_date = datetime.now().strftime("%Y-%m-%d")

    record = f"""# {args.title}

**类型**: {args.type}
**来源**: {args.source}
**记录日期**: {current_date}

## 背景

{args.background if args.background else "待补充"}

## 新增知识 / 修正内容

{args.content}

## 对当前成本计算规则的影响

{args.impact if args.impact else "待评估"}

## 后续处理建议

{args.suggestion if args.suggestion else "待讨论"}

## 是否已合并到主规则

**否**

---

*此知识记录位于 knowledge/ 目录，仅作为反馈池。正式规则需经人工确认后合并到 SKILL.md 或 references/ 文件中。*
"""
    return record


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="知识记录脚本 - 记录成本计算过程中的新知识",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  python scripts/knowledge_logger.py \\
    --type edge_case \\
    --title "右舵适配复杂场景" \\
    --source "user_feedback" \\
    --content "某些右舵项目不仅涉及算法适配，还涉及UI镜像、摄像头角度变化和测试场景重采样，实际投入可能超过标准2人月。" \\
    --impact "右舵适配不应永远固定为2人月，后续可拆分为标准右舵和复杂右舵。" \\
    --suggestion "建议在 premium_items.md 中新增复杂右舵适配规则。"
        """
    )

    # 必填参数
    parser.add_argument(
        "--type",
        required=True,
        choices=["knowledge_gap", "correction", "experience", "rule_update", "edge_case"],
        help="知识类型"
    )
    parser.add_argument(
        "--title",
        required=True,
        help="知识标题"
    )
    parser.add_argument(
        "--source",
        required=True,
        choices=["user_feedback", "project_case", "manual_update", "discovery", "other"],
        help="知识来源"
    )
    parser.add_argument(
        "--content",
        required=True,
        help="知识正文内容"
    )

    # 可选参数
    parser.add_argument(
        "--background",
        help="背景信息"
    )
    parser.add_argument(
        "--impact",
        help="对成本规则的影响"
    )
    parser.add_argument(
        "--suggestion",
        help="后续处理建议"
    )

    args = parser.parse_args()

    # 获取脚本所在目录的父目录（project-cost-calculator）
    script_dir = Path(__file__).parent
    project_dir = script_dir.parent
    knowledge_dir = project_dir / "knowledge"

    # 创建 knowledge 目录（如果不存在）
    knowledge_dir.mkdir(parents=True, exist_ok=True)

    # 获取下一个编号
    next_num = get_next_number(knowledge_dir)

    # 生成文件名
    safe_title = sanitize_filename(args.title)
    filename = f"{next_num:03d}_{safe_title}.md"
    filepath = knowledge_dir / filename

    # 生成知识记录内容
    record_content = generate_knowledge_record(args)

    # 写入文件
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(record_content)

    print(f"✓ 知识记录已保存: {filepath}")
    print(f"  类型: {args.type}")
    print(f"  标题: {args.title}")
    print(f"  来源: {args.source}")
    print(f"\n提示: 此记录位于 knowledge/ 反馈池，需经人工确认后才能合并到主规则中。")


if __name__ == "__main__":
    main()
