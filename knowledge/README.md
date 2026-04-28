# Skill 自进化知识库

这个目录用于记录 Project Cost Calculator Skill 在使用过程中获得的新知识、用户反馈和经验总结。

## 知识记录触发条件

当以下情况发生时，应在此目录中创建新的知识记录：

1. **知识缺口** - 遇到当前产品货架或成本规则无法覆盖的新场景
2. **用户纠正** - 用户指出了计算错误或提供了更准确的数据
3. **成功经验** - 发现了有效的成本估算方法或项目分析技巧
4. **规则更新** - 成本基线、增项规则或利润率标准的变更
5. **边缘案例** - 特殊项目的处理方式和结果

## 知识记录格式

使用 `knowledge/TEMPLATE.md` 作为模板创建新记录。每条知识应包含：

- **类型** (type): `knowledge_gap` | `correction` | `experience` | `rule_update` | `edge_case`
- **日期** (date): 记录日期，格式 YYYY-MM-DD
- **标题** (title): 简洁描述
- **场景** (context): 发生的场景或问题
- **内容** (content): 详细的知识内容
- **影响** (impact): 对 Skill 的影响范围
- **状态** (status): `pending` | `applied` | `archived`

## 知识应用流程

```
记录新知识 → 分类标记 → 定期review → 合并到主文档 → 更新版本号
```

## 知识索引

| 文件名 | 类型 | 日期 | 状态 | 摘要 |
|--------|------|------|------|------|
| 001_new_soc_cost.md | correction | 2026-04-28 | pending | 新SOC适配成本从7.5万调整为10万 |
| 002_profit_margin_flexibility.md | rule_update | 2026-04-28 | pending | 战略项目利润率可适当降低 |

---

*知识库最后更新: 2026-04-28*
