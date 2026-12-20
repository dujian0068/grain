# 小满（grain）

小满是一套投资研究 Skill 和 Prompt，覆盖美股、A 股、港股、ETF、比特币及金银等商品。行情、检索与计算通过宿主绑定的 MCP 工具完成。使用本项目无需安装 Python 或启动本地脚本。

## 角色配置

| 角色 | 提示词 | 绑定的 Skill |
| --- | --- | --- |
| Planner | [plan.md](prompts/plan.md) | [综合投顾](skills/grain-advisor/SKILL.md) |
| Executor | [executor.md](prompts/executor.md) | [宏观](skills/grain-macro-research/SKILL.md)、[行业](skills/grain-industry-research/SKILL.md)、[公司](skills/grain-equity-research/SKILL.md)、[市场](skills/grain-market-analysis/SKILL.md)、[风险](skills/grain-portfolio-risk/SKILL.md) |

Knit 只需创建一个 Executor。[执行器描述](prompts/executor-description.md) 填到 Planner 可见的描述栏。每次调用独立执行一项，完整个股研究默认五项，现货跳过公司估值。共用原始资料由 Planner 核取并直接下发，专项回传只供 Planner 核验与汇总。

## MCP 工具

本机 Knit 的服务基址为 `http://127.0.0.1:8765`，MCP 客户端入口为 `http://127.0.0.1:8765/mcp`。按角色绑定下列公开工具名。其他环境使用对应网关地址。

```json
{
  "planner": [
    "get_current_time",
    "quote_stock_basicinfo",
    "quote_market_snapshot",
    "tavily_search",
    "tavily_extract",
    "quote_financials_statements",
    "quote_financials_revenue_breakdown",
    "calculator"
  ],
  "executor": [
    "tavily_search",
    "tavily_extract",
    "quote_macro_indicator_list",
    "quote_macro_indicator_history",
    "quote_industrial_chain_list",
    "quote_industrial_chain_by_stock",
    "quote_industrial_plate_stock",
    "quote_financials_statements",
    "quote_financials_revenue_breakdown",
    "quote_valuation_detail",
    "calculate_valuation",
    "quote_trading_days",
    "quote_history_kline",
    "quote_corporate_actions_rehab",
    "calculate_market_metrics"
  ]
}
```

`calculate_valuation` 和 `calculate_market_metrics` 由 MCP 服务提供。需要调仓压力测试或绩效复盘时，可为 Executor 增挂 `simulate_portfolio` 和 `calculate_performance`。仅在模型、日志和计算均满足本地处理要求时使用脱敏账户汇总。其他可选工具见各专项的取证说明。

## 维护与发布

- 修改 [skills/](skills/) 下的 `SKILL.md` 和按需读取的 `references/`。[报告段落](skills/grain-advisor/references/delivery.md)定义答复格式。[AGENTS.md](AGENTS.md) 和 `.agents/skills/` 的相对链接供 Codex 使用。
- Knit 按角色分别上传六个 Skill。独立打包时，专项引用的综合投顾资料需随包复制并改为包内相对链接。综合投顾对专项的入口引用保留 Skill 名称。上传预览时检查引用文件可读。
- 只做投资研究与模拟，不代交易。风险专项不联网，账户资料不发给公开查询工具。
