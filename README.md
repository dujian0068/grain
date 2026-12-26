# 小满（grain）

小满是一套投资研究 Skill 和 Prompt，覆盖美股、A 股、港股、ETF、比特币及金银等商品。可使用宿主自带工具，也可接入自己的 MCP 服务。仓库只提供研究方法和提示词，无需安装 Python 或启动本地脚本。

## 角色配置

| 角色 | 提示词 | 绑定的 Skill |
| --- | --- | --- |
| Planner | [plan.md](prompts/plan.md) | [综合投顾](skills/grain-advisor/SKILL.md) |
| Executor | [executor.md](prompts/executor.md) | [宏观](skills/grain-macro-research/SKILL.md)、[行业](skills/grain-industry-research/SKILL.md)、[公司](skills/grain-equity-research/SKILL.md)、[市场](skills/grain-market-analysis/SKILL.md)、[风险](skills/grain-portfolio-risk/SKILL.md) |

Knit 只需创建一个 Executor。[执行器描述](prompts/executor-description.md) 填到 Planner 可见的描述栏。每次调用独立完成一项。共用原始资料由 Planner 核取并直接下发，专项回传只供 Planner 核验与汇总。

完整研究、综合买卖判断和开放式走势预测默认由 Planner 并行调用同一个 Executor 五次。个股各用一个专项。现货、ETF 和指数跳过公司估值，市场分两次分别核标的自身表现和外部对照或产品机制。换标的追问沿用意图并重新分工。只问报价、历史涨跌或指定某个专项时只派对应任务。

在轻舟的运行记录里展开调用，核对同一轮的五个任务、每次加载的 Skill 和各自的回传。两个市场任务应有不同的研究问题和取数范围。计划中的条目数不能证明实际派发次数。

## 需要哪些工具

**没有专用 MCP 也可以使用小满。** 按你要做的研究选择工具。下文的工具名来自一套参考配置，可以用其他服务提供的等效能力。仓库不附带行情订阅、服务地址或密钥。

- **只分析已有材料**，让 Agent 能读取用户提供的文字、表格或文件即可。用户限定资料范围时，不联网补数。
- **从公开资料开始研究**，给 Planner 和 Executor 提供网页搜索、正文读取，给 Planner 提供带时区的时钟和基础计算能力。宿主已有的能力无需重复接入。搜索摘要只用于定位原文。
- **需要现价、历史走势或财报对比**，按下表增加能覆盖目标市场的只读数据源。先确认支持的品种、行情延迟、历史区间与权限。无需开通交易权限。

### 按角色配置

| 谁使用 | 需要的能力 | 结果至少要能核对 | 缺少专用接口时 |
| --- | --- | --- | --- |
| Planner | 研究时钟、标的识别、最新报价 | 市场与代码、交易对或合约、价格与单位、币种、价型、报价时间及时区、延迟 | 用宿主时钟，核交易场所或行情发布方原文。没有有效现价时只报可核时点，暂停依赖现价的判断 |
| Planner | 公开数字复算 | 算式、单位、输入精度与结果 | 用可复查的简单算式。普通计算器不能证明估值模型适用 |
| 两个角色 | 网页检索、读网页或 PDF 原文 | 发布机构、原件链接、发布时间、表头、行与脚注 | 已有原件可直接读。只有摘要时不确认关键数字 |
| Planner 和公司、行业专项 | 利润表、资产负债表、现金流量表、业务和地区分部 | 主体、合并范围、报告期、披露日、币种与数量级 | 查交易所公告、公司年报和附注。共用数据由 Planner 查一次，专项只补委托范围内的缺项 |
| Executor · 宏观 | 经济指标与历史序列、政策原文 | 地区、指标定义、单位、观测期、发布日期与修订版本 | 查央行、统计机构和监管部门原表 |
| Executor · 行业 | 行业分类、产业链、可比公司、供需与库存 | 分类版本、成员范围、统计期、样本和单位 | 查行业协会、指数编制方和企业披露。加密资产按需核链上统计方法 |
| Executor · 公司 | 历史估值倍数、估值与情景测算 | 估值日期、盈利口径、模型输入、假设、每股结果及比价限制 | 用已核材料解释盈利和估值假设。无法验证的价差和目标价不输出 |
| Executor · 市场 | 交易日历、历史行情、基准、复权和公司行动 | 交易日、时段、收盘价、成交额、分红拆股、复权口径 | 查交易所或指数商历史记录。只有两个端点时只算区间收益，不报期间最大回撤 |
| Executor · 风险 | 按题设测算损失、调仓压力或绩效 | 持仓和现金口径、冲击假设、费用、外部现金流与日期 | 只用题设和 Planner 下发的资料，给单位损失或条件公式。风险专项不联网取数 |

**按品种补充。** ETF 需要管理人持仓、净值、跟踪基准和费用。金银需要区分现货、定盘、期货与实物报价，换算克价时核同期汇率。比特币需要明确场所、交易对和时间窗口。证券行情工具未覆盖的品种，不能用同名股票或 ETF 价格代替。

### 没有同名 MCP 时怎么接

行情可参考[富途 MCP 接入指南](https://open.futunn.com/zh-cn/mcp-docs/quick-start)。网页搜索与原文提取可选 [Tavily MCP](https://docs.tavily.com/documentation/mcp) 或 [Exa MCP](https://exa.ai/docs/get-started/exa-mcp)。任选已有且获授权的服务即可，具体工具名、字段和权限以客户端实际显示为准。

轻舟使用 [Keenable](https://keenable.ai/mcp) 时，给两个角色绑定 `keenable_search_web_pages` 和 `keenable_fetch_page_content`。搜索用自然语言 `query`，在 `objective` 中说明目标和来源约束，用 `site` 传单个裸域名。常规检索可省略 `snippet_max_length`，填写时必须是 180 至 10000 的整数。下面是一次只负责定位的请求。

```json
{
  "query": "Federal Reserve FOMC statement issued September 18, 2024",
  "objective": "Find the Federal Reserve's original policy statement from this meeting. Exclude minutes, news coverage and summaries.",
  "site": "federalreserve.gov",
  "max_results": 5,
  "output_format": "json",
  "disable_cards": true
}
```

用 `keenable_fetch_page_content` 读取原件，`urls` 传实际链接数组，`output_format` 设为 `json`，同一会话沿用搜索返回的 `session_id`。省略 `prompt` 以取得网页正文，逐页检查 `content`、错误和截断。复测时分别记录搜索命中、目录定位和网址直读。仅返回首页、摘要或链接不能算正文核验通过。

例如，你的行情工具叫 `get_quote`，能返回证券身份、价格、价型、币种、报价时间和延迟，就可以承担 `quote_market_snapshot` 的取价职责。只给 Planner 挂载。根据该工具的定义传参，不照搬示例接口的 `code_list`。一个工具可以覆盖多项能力，也可以用多个来源补齐。

**四个专用计算工具均按需接入。** 仓库不提供这些工具的服务端。缺少专用计算时，只交付有足够数据且能复核的部分。估值工具明确拒绝比价时，不能换计算器绕过。涉及个人账户的计算，须先确认模型、日志和计算服务均在获准的本地环境处理且数据不外发。

| 参考工具名 | 用途 |
| --- | --- |
| `calculate_valuation` | 公司估值、多模型与现金流情景，核对[比价资格](skills/grain-advisor/references/evidence.md#比价资格) |
| `calculate_market_metrics` | 对齐行情与基准后计算相对收益、回撤、波动和流动性 |
| `simulate_portfolio` | 比较调仓前后持仓、现金、情景损失与约束 |
| `calculate_performance` | 区分外部资金流和投资盈亏，计算分期及累计绩效 |

<details>
<summary>展开参考配置 · Planner 8 项，Executor 15 项</summary>

以下是便于核对的工具名单，包含可选的估值和市场计算。按实际工具名称绑定，同一名称可供两个角色使用。两组重合 4 项，合计 19 个不同工具。

```json
{
  "planner": [
    "get_current_time",
    "quote_stock_basicinfo",
    "quote_market_snapshot",
    "keenable_search_web_pages",
    "keenable_fetch_page_content",
    "quote_financials_statements",
    "quote_financials_revenue_breakdown",
    "calculator"
  ],
  "executor": [
    "keenable_search_web_pages",
    "keenable_fetch_page_content",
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

</details>

<details>
<summary>展开其他按需工具 · 筛选、事件、盘口与组合等</summary>

| 使用方 | 适用任务 | 示例工具名 |
| --- | --- | --- |
| Planner | 条件选股 | `quote_stock_screen` |
| Planner | 多项共用历史行情 | `quote_trading_days`、`quote_history_kline` |
| 两个角色 | 备用网页搜索与正文读取 | `web_search_exa`、`web_fetch_exa` |
| 宏观 | 数据日程、议息预期和点阵图 | `quote_economic_calendar_search`、`quote_fed_watch_target_rate`、`quote_fed_watch_dot_plot` |
| 行业 | 产业链详情、板块归属和成员 | `quote_industrial_chain_detail`、`quote_owner_plate`、`quote_plate_stock` |
| 行业 | 从股票反查关联基金 | `quote_equity_related_etf` |
| 公司 | 分红与回购记录 | `quote_corporate_actions_dividends`、`quote_corporate_actions_buybacks` |
| 市场 | 时区换算、板块宽度、市场状态与盘口 | `convert_timezone`、`quote_plate_indicator`、`quote_market_state`、`quote_order_book` |
| 风险 | 仅限合规本地环境的组合测算 | `simulate_portfolio`、`calculate_performance` |

</details>

## 维护与发布

- 修改 [skills/](skills/) 下的 `SKILL.md` 和按需读取的 `references/`。[报告段落](skills/grain-advisor/references/delivery.md)定义答复格式。[AGENTS.md](AGENTS.md) 说明研究分工。
- 如需 Codex 自动发现项目 Skill，可在本机 `.agents/skills/` 下为每个 Skill 建立指向 `../../skills/同名目录` 的软链接。Git 会忽略这些本地链接。
- 在仓库根目录运行 `python3 scripts/pack_knit.py`（Python 3.9+，仅用标准库），即可在 `workspaces/knit/` 生成六个独立 ZIP。脚本把专项引用的综合投顾资料复制到包内并校验相对路径，综合投顾入口只保留专项名称。生成包不改变源文件或已有的 `skills/*.zip`。
- 在 Knit 分别上传六个 ZIP，再按角色选择对应版本。更新同名 Skill 后，已绑定的角色仍指向原版本。保存草稿后用新会话试运行。
- 只做投资研究与模拟，不代交易。风险专项不联网，账户资料不发给公开查询工具。
