# 跨国财务面板官方来源与口径台账（2019–2025）

本台账与 `panel_financials_2019_2025.csv` 一一对应。所有非空数值均取自一手经审计官方年报或 SEC EDGAR 官方 XBRL 申报文件，取数核验日期统一为 **2026-12-06**。

- 空值规则：`—` 表示结构性不适用（非银行主体无客户存款与银行监管资本充足率）；`N/A` 表示指标适用但对应年份未单列披露、审计延迟或分母为负无经济学意义。

---

## 一、LendingClub（美国 · 持牌数字银行化 · US GAAP · `USD_M`）

| `source_id` | 官方文件全称与发布主体 | 报告期间与提交日期 | 官方原始链接 / SEC 申报号 |
| :--- | :--- | :--- | :--- |
| `LC_10K_2019` | LendingClub Corporation Form 10-K (SEC) | FY2019（2020-02 提交） | `https://www.sec.gov/Archives/edgar/data/1409970/000140997020000212/` |
| `LC_10K_2020` | LendingClub Corporation Form 10-K (SEC) | FY2020（2021-03-11） | `https://www.sec.gov/Archives/edgar/data/1409970/000140997021000016/lc-20201231.htm` |
| `LC_10K_2021` | LendingClub Corporation Form 10-K (SEC) | FY2021（2022-02-11） | `https://www.sec.gov/Archives/edgar/data/1409970/000140997022000006/lc-20211231.htm` |
| `LC_10K_2022` | LendingClub Corporation Form 10-K (SEC) | FY2022（2023-02-09） | `https://www.sec.gov/Archives/edgar/data/1409970/000140997023000012/lc-20221231.htm` |
| `LC_10K_2023` | LendingClub Corporation Form 10-K (SEC) | FY2023（2024-02-16） | `https://www.sec.gov/Archives/edgar/data/1409970/000140997024000009/lc-20231231.htm` |
| `LC_10K_2024` | LendingClub Corporation Form 10-K (SEC) | FY2024（2025-02-13） | `https://www.sec.gov/Archives/edgar/data/1409970/000140997025000009/lc-20241231.htm` |
| `LC_10K_2025` | LendingClub Corporation Form 10-K (SEC) | FY2025（2026-02-12） | `https://www.sec.gov/Archives/edgar/data/1409970/000140997026000018/lc-20251231.htm` |

- **合并范围与实体层级**：LendingClub Corporation 合并报表（CIK `0001409970`，SEC 实体名现更名为 Happen, Inc.）；2021 年 2 月收购 Radius Bank 成为银行控股公司并设立全资子公司 LC Bank。
- **原始科目与重分类口径**：
  - `total_revenue` = `RevenuesNetOfInterestExpense`（2019–2020 采用 `LC_10K_2021` 银行口径重分类比较列，确保 2019–2025 全序列一致：`net_interest_income + fee_other_income = total_revenue`）；
  - `net_interest_income` = `InterestAndDividendIncomeOperating - InterestExpense`（2019–2023 同时与 `InterestIncomeExpenseNet` 交叉核验一致）；
  - `fee_other_income` = `NoninterestIncome`；`net_income` = `NetIncomeLoss`；`total_assets` = `Assets`；`customer_deposits` = `Deposits`（2019–2020 未持牌银行标 `—`）；
  - `cir_pct` = `NoninterestExpense / RevenuesNetOfInterestExpense × 100`（2021 年算得 `80.79%`，与 10-K 披露的 Efficiency Ratio `80.8%` 一致）；
  - `roa_pct` / `roe_pct`：2021–2023 直接采 10-K 披露 ROA/ROE；2024–2025 ROA 直接采 10-K 披露值（0.5%、1.3%），ROE 按期初期末平均股东权益计算（3.96%、9.55%，10-K 同期披露 ROTCE 分别为 4.3%、10.2%）；2019–2020 按期初期末平均资产/权益计算；
  - `npl_or_dpd_pct`：采用 10-K 披露的持有至到期摊余成本贷款**净核销率（Net Charge-off Ratio）**（2021–2025 分别为 0.5%、2.1%、5.0%、5.8%、3.6%）；2019–2020 未设银行 HFI 组合标 `N/A`；
  - `cet1_or_car_pct`：采用 10-K 披露的 LendingClub Corporation 合并 **CET1 Capital Ratio**（2021–2025：21.3%、15.8%、17.9%、17.3%、17.4%）；2019–2020 标 `—`。

---

## 二、Zopa（英国 · 持牌数字银行化 · IFRS · `GBP_M`）

| `source_id` | 官方文件全称与发布主体 | 报告期间与批准/发布日期 | 官方原始链接 |
| :--- | :--- | :--- | :--- |
| `ZOPA_ARA_2020` | Zopa Group Limited Annual Report and Financial Statements 2020 | FY2020（UK Co. 10624955） | `https://www.datocms-assets.com/23873/1658822618-zopa-group-limited-annual-report-and-financial-statements-2020.pdf` |
| `ZOPA_ARA_2022` | Zopa Group Limited Annual Report and Accounts 2022 | FY2022（2023-05-19 批准，含 2021/2020 重述） | UK Companies House / Zopa Group Official ARA 2022 (pp. 4–5, 29, 73–74) |
| `ZOPA_ARA_2023` | Zopa Group Limited Annual Report and Accounts 2023 | FY2023（UK Co. 10624955） | UK Companies House / Zopa Group Official ARA 2023 (pp. 4–5, 27–28) |
| `ZOPA_ARA_2025` | Zopa Group PLC Annual Report and Accounts 2025 | FY2025（含 2024/2023 比较列） | `https://www.datocms-assets.com/23873/1773840775-zopa-group-plc-2025-ara.pdf` (pp. 4–6, 30–32, 65, 94–95) |

- **合并范围与实体层级**：Zopa Group Limited / Zopa Group PLC（英国注册号 `10624955`）合并报表，包含全资持牌数字银行子公司 Zopa Bank Limited。2020 年获英国完整银行牌照，随后有序退出历史 P2P 业务，故面板自 2020 年起算。
- **原始科目与口径说明**：
  - `total_revenue` = 合并综合收益表 `Total operating income`（2025 年为 £359.55m；注：2025 年报摘要另披露含毛手续费口径的 `Total revenue` £377.1m，本表统一采法定合并损益表 `Total operating income` 保持 2020–2025 口径一致）；
  - `net_interest_income` = `Net interest income`；`fee_other_income` = 净手续费、其他经营收入、终止确认净收益与公允价值变动合计（2021 年加密 PDF 未展开科目明细，2022 年存在报表重分类差异，均严守不倒挤原则标 `N/A`）；
  - `net_income` = 合并税后净利润 `Profit/(loss) after tax`（2023 年含首次确认递延所得税资产，税前利润 PBT 为 £10.8m；2024 年 PBT £28.8m；2025 年 PBT £42.6m、Underlying PBT £65.0m）；
  - `total_assets` = `Total assets`（2020、2021 年采 `ZOPA_ARA_2022` Note 35 认股权证重述后数值）；`customer_deposits` = `Deposits by customers`；
  - `cir_pct` = 法定综合收益表 `Operating expenses / Total operating income × 100`（2025 年为 `139.26/359.55 = 38.73%`；年报另披露剔除股权激励口径为 `35.3%`）；
  - `roa_pct` / `roe_pct`：按期初期末平均总资产与平均总权益计算（2024–2025 总权益按资产减负债精确核得 £496.45m、£628.55m，与审计师重要性基准 £6.285m = 1% 净资产一致）；
  - `npl_or_dpd_pct`：风险成本率 **Cost of risk %**，为合并综合收益表净预期信用损失费用除以月均毛贷款余额。它度量当期信用损失费用，和贷款余额的逾期、不良分类及实际净核销分别列示。
    - `ZOPA_ARA_2022`（第 4–5、73–74 页，核心财务 KPI 与 APM）：2021 年 £41.6m / £525.2m = 7.92%；2022 年 £100.6m / £1,735.0m = 5.80%。
    - `ZOPA_ARA_2023`（第 4–5、27–28 页，核心财务 KPI 与 APM）：2023 年 £122.8m / £2,393.5m，年报列示 5.10%（按原披露一位小数换写）。
    - `ZOPA_ARA_2025`（第 4–6、94–95 页，核心财务 KPI 与 APM）：2024 年 5.30%，2025 年 4.90%，均为年报披露值。
  - `cet1_or_car_pct`：集团年报披露 2025 年末 CET1 资本额 £483.39m 与总资本资源 £636.49m，二者均为金额。合并主报表未逐年列示完整 CET1 比率，面板记 `N/A`，完整比率另见 Pillar 3 报告。统一年度放贷额 `origination_volume` 记 `N/A`。

---

## 三、网商银行（中国 · 互联网小贷升级持牌银行参照 · CAS · `CNY_100M`）

| `source_id` | 官方文件全称与发布主体 | 报告期间 | 官方原始来源 |
| :--- | :--- | :--- | :--- |
| `MYBANK_AUDIT_2021` | 浙江网商银行股份有限公司 2021 年度已审财务报表及附注 | FY2021（含 2020 比较列） | 中国货币网 `https://www.chinamoney.com.cn/dqs/cm-s-notice-query/fileDownLoad.do?mode=open&contentId=2956023&priority=0` (pp. 52, 60–62) |
| `MYBANK_AR_2022` | 浙江网商银行股份有限公司 2022 年度报告 | FY2022（含 2021/2020 比较列） | 中国货币网 / 网商银行官方 2022 年度报告（主要会计数据摘要与财务报表附注） |
| `MYBANK_AR_2024` | 浙江网商银行股份有限公司 2024 年度报告 | FY2024（含 2023/2022 比较列） | 中国货币网 / 网商银行官方 2024 年度报告（第 13–14 页会计数据与财务指标摘要） |
| `MYBANK_AR_2025` | 浙江网商银行股份有限公司 2025 年度报告 | FY2025（含 2024/2023 比较列） | 网商银行官网官方 2025 年度报告（第 12–14 页会计数据与财务指标摘要） |
| `MYBANK_AUDIT_2025` | 浙江网商银行股份有限公司 2025 年度审计报告利润表 | FY2025（含 2024 比较列） | 网商银行官方 2025 年度审计报告（第 6 页利润表，单位：人民币元） |

- **实体界定**：浙江网商银行股份有限公司为持牌民营商业银行，承接阿里小贷（小额贷款公司）的小微线上信贷业务基因，**并非 P2P 转型机构**，在研究中作为“互联网小贷升级持牌数字银行”的本土参照。2019 年一手审计原表未纳入本地缓存，不采媒体转述，故面板覆盖 2020–2025 年。
- **原始科目与口径说明**：
  - 金额均由年报“人民币千元”或审计报告“人民币元”精确换算为亿元（`CNY_100M`）；
  - 2024、2025 年核心指标与任务锁定锚点完全一致（2024：资产 4710.35、营收 213.14、净利 31.66、不良率 2.30%；2025：资产 5045.88、营收 205.63、净利 32.93、不良率 2.19%）；
  - `fee_other_income`：2024–2025 取自利润表全部非利息收入合计（手续费及佣金净收入 + 其他收益 + 投资收益 + 公允价值变动损益 + 汇兑损益，分别为 53.80 亿元、48.69 亿元，其中手续费及佣金净收入为 43.75 亿元、42.33 亿元）；2020–2021 取自审计附注披露的手续费及佣金净收入（19.28 亿元、37.79 亿元）；
  - `customer_deposits`：2022–2025 取自年报摘要“客户存款”；2020–2021 取自 `MYBANK_AUDIT_2021` 附注“吸收存款”余额；
  - `cir_pct`：商业银行口径为业务及管理费 / 营业收入 × 100%。`MYBANK_AUDIT_2021`（第 52、60–62 页，利润表及附注 37《业务及管理费》）：2020 年业务及管理费 2,416,932,679.13 元（24.1693 亿元）/ 营业收入 86.18 亿元 = 28.05%；2021 年业务及管理费 3,768,463,460.13 元（37.6846 亿元）/ 营业收入 13,903,064 千元（139.0306 亿元）= 27.11%。2024–2025 年为 21.65%、23.65%（并入研发费用分别为 26.54%、28.57%）；2022–2023 年管理费用未纳入本面板，标 `N/A`。
  - `npl_or_dpd_pct`：年报五级分类**不良贷款率**（2024、2025 年年报注①明示信用类不良贷款按逾期 30 天从严口径计算；2024 年逾期 60 天行业通用口径为 2.00%）；
  - `cet1_or_car_pct`：统一采用**核心一级资本充足率（CET1）**（2021–2025：8.86%、8.47%、8.60%、8.99%、9.23%；同期资本充足率 CAR 为 12.50%、11.50%、11.30%、11.51%、11.63%）。

---

## 四、陆金所控股（中国 · 非银重担保助贷转型 · IFRS · `CNY_100M`）

| `source_id` | 官方文件全称与发布主体 | 报告期间与提交日期 | 官方原始链接 / SEC 申报号 |
| :--- | :--- | :--- | :--- |
| `LUFAX_20F_2020` | Lufax Holding Ltd Form 20-F (SEC) | FY2020（2021-03-11，含 2019 比较列） | `https://www.sec.gov/Archives/edgar/data/1816007/000119312521077780/d13225d20f.htm` |
| `LUFAX_20F_2021` | Lufax Holding Ltd Form 20-F (SEC) | FY2021（2022-05-02） | `https://www.sec.gov/Archives/edgar/data/1816007/000119312522135270/d269409d20f.htm` |
| `LUFAX_20F_2024R` | Lufax Holding Ltd Form 20-F for FY2024（安永审计重述版） | FY2024（**2026-02-17 提交**，含 2022–2023 重述数据） | `https://www.sec.gov/Archives/edgar/data/1816007/000119312526053042/d936217d20f.htm` |
| `LUFAX_2025_DELAY` | 陆金所控股 2025 年度业绩与审计延迟公告 | FY2025（延迟审计中） | 按本任务锁定口径与公司延迟审计公告，2025 年指标留空（`N/A`） |

- **合并范围与重述说明**：Lufax Holding Ltd（CIK `0001816007`）IFRS 合并报表。公司审计师由 PwC 更换为安永华明（EY）并对 2022–2023 年财报执行重述，2022–2024 年全部财务数字严格采用 2026-02-17 提交的 `LUFAX_20F_2024R` 重述后口径；2025 年按任务锁定规则全行指标留空（`N/A`），结构性非银字段 `customer_deposits`、`cet1_or_car_pct` 标 `—`。
- **原始科目与口径说明**：
  - `total_revenue` = `Total income`（IFRS `RevenueAndOperatingIncome`）；
  - `net_interest_income` = `Net interest income`；`fee_other_income` = `Total income - Net interest income`（涵盖技术平台收入、担保收入、投资收益与其他收入）；
  - `net_income` = `Net profit/(loss) for the year`（合并口径）；`total_assets` = `Assets`；
  - `cir_pct` = 2021–2024 合并利润表 `Operating expenses / Total income × 100`（不含信用减值损失与财务费用）；
  - `roa_pct` / `roe_pct`：按期初期末平均总资产与平均总权益计算（2021–2024 总权益取自重述后 XBRL `Equity`）；
  - `npl_or_dpd_pct`：全平台促成贷款总计 **DPD 90+ 逾期率**。2019–2021 取 `LUFAX_20F_2021`（第 93 页）的 0.80%、1.20%、1.20%；2022–2024 取 `LUFAX_20F_2024R`（第 100 页，DPD 90+ Delinquency Rates by Type of Loan 表的 All loans 行）：2.60%、4.10%、2.90%。同期一般无抵押贷款为 3.00%、4.60%、2.90%，有抵押贷款为 1.20%、2.60%、2.90%，均保留在口径说明中。

---

## 五、Prosper（美国 · 存续非银撮合对照 · US GAAP · `USD_M`）

| `source_id` | 官方文件全称与发布主体 | 报告期间与提交日期 | 官方原始链接 / SEC 申报号 |
| :--- | :--- | :--- | :--- |
| `PROSPER_10K_2019` | Prosper Marketplace, Inc. & Prosper Funding LLC Form 10-K | FY2019（2020-03-20） | `https://www.sec.gov/Archives/edgar/data/1416265/000141626520000156/prosper-20191231.htm` |
| `PROSPER_10K_2020` | Prosper Marketplace, Inc. & Prosper Funding LLC Form 10-K | FY2020（2021-03-15） | `https://www.sec.gov/Archives/edgar/data/1416265/000141626521000134/prosper-20201231.htm` |
| `PROSPER_10K_2021` | Prosper Marketplace, Inc. & Prosper Funding LLC Form 10-K | FY2021（2022-03-28） | `https://www.sec.gov/Archives/edgar/data/1416265/000141626522000167/prosper-20211231.htm` |
| `PROSPER_10K_2022` | Prosper Marketplace, Inc. & Prosper Funding LLC Form 10-K | FY2022（2023-03-29） | `https://www.sec.gov/Archives/edgar/data/1416265/000141626523000011/prosper-20221231.htm` |
| `PROSPER_10K_2023` | Prosper Marketplace, Inc. & Prosper Funding LLC Form 10-K | FY2023（2024-03-22） | `https://www.sec.gov/Archives/edgar/data/1416265/000141626524000007/prosper-20231231.htm` |
| `PROSPER_10K_2024` | Prosper Marketplace, Inc. & Prosper Funding LLC Form 10-K | FY2024（2025-03-26） | `https://www.sec.gov/Archives/edgar/data/1416265/000141626525000006/prosper-20241231.htm` |
| `PROSPER_10K_2025` | Prosper Marketplace, Inc. & Prosper Funding LLC Form 10-K | FY2025（2026-03-26） | `https://www.sec.gov/Archives/edgar/data/1416265/000141626526000012/prosper-20251231.htm` |

- **合并范围与口径说明**：Prosper Marketplace, Inc.（CIK `0001416265`）与全资子公司 Prosper Funding LLC（CIK `0001542574`）联合 Form 10-K。非银行模式（合作放款银行为 WebBank），故 `customer_deposits` 与 `cet1_or_car_pct` 全年标 `—`。
  - `total_revenue` = `Revenues`（含公允价值净变动项，因此 `net_interest_income + fee_other_income` 与 `total_revenue` 存在公允价值调节差，均按 10-K 原始 XBRL 行项目如实填列）；
  - `net_interest_income` = `InterestIncomeExpenseNet`；`fee_other_income` = `NoninterestIncome`；`net_income` = `NetIncomeLoss`；`total_assets` = `Assets`；
  - `origination_volume` = 10-K Item 1 披露的年度个人贷款平台撮合发放额（2019–2025 分别为 $2.7B、$1.5B、$1.9B、$3.3B、$2.2B、$2.2B、$2.7B，换算为 `USD_M`；2023–2025 机构整贷渠道占比升至 89%、92%、94%）；
  - `cir_pct` = `OperatingExpenses / Revenues × 100`；`roa_pct` 按期初期末平均总资产计算；
  - `roe_pct`：Prosper 2018–2025 年合并股东权益持续为负（−$298.5m 至 −$538.8m），ROE 无经济学意义，统一标 `N/A`。
