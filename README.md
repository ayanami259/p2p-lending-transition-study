# “去信息中介化”与持牌收敛

本研究基于 LendingClub、Zopa、网商银行、陆金所控股和 Prosper 的 2019—2025 年官方披露，比较资金来源、信用风险承担、盈利与贷款发放。财务面板包含 33 条机构年度记录、19 个字段，按来源台账保留机构本币单位、会计准则和原生指标定义。

## 三大对照轨道

| 对照轨道 | 细分样本与机构 | 资金来源与风险承担 |
| --- | --- | --- |
| 持牌数字银行化 | LendingClub、Zopa | 利用客户存款支持表内贷款。LendingClub 同时向机构销售部分贷款。 |
| 互联网小贷升级持牌银行参照 | 网商银行 | 小微信贷能力纳入持牌商业银行，由存款等负债支持。 |
| 非银风险共担与撮合 | 重担保助贷，陆金所控股 | 与银行和信托等合作，通过担保和表内信贷承担风险。 |
| 非银风险共担与撮合 | 存续非银撮合，Prosper | 由 WebBank 放款，机构整贷承接大部分发放资产。 |

## 主要结果

- 持牌组净利息收入占比均值为 70.81%，非银组为 22.50%，按未舍入值计算相差 48.30 个百分点。Welch $t=6.83$，一万次双侧置换的 $p=0.000100$。成本收入比对应 $p=0.047895$，ROA 与 ROE 分别为 $0.453055$ 和 $0.218278$。
- 最新有效年度的净利息收入占比为 Zopa 99.94%、网商银行 76.32%、LendingClub 62.64%、陆金所控股 50.22%（2024 年）、Prosper 10.41%。
- 网商银行 2020、2021、2024 和 2025 年 CIR 分别为 28.05%、27.11%、21.65% 和 23.65%。陆金所 DPD 90+ 逾期率于 2023 年达六年峰值 4.10%。Zopa 的 Cost of risk 为当期信用损失费用口径，由 2021 年 7.92% 降至 2025 年 4.90%。
- 2024—2025 年美国两家样本的放贷规模分别回升 32.85%（LendingClub）和 22.73%（Prosper）。同期 Prosper 的机构整贷占比升至 94%。

## 研究文件

| 材料 | 内容 |
| --- | --- |
| [完整报告](report.md) | 六节正文、五张图、实证表和 26 条参考文献 |
| [财务面板](data/panel_financials_2019_2025.csv) · [来源台账](data/data_sources.md) | 原始数据、取数科目、计算式与披露文件 |
| [核验清单](data/verified_facts.txt) · [实证表](data/summary_tables.tex) | 年度系列、结构对照与组间置换结果 |
| [自定义 Skill](skill/fintech-transition-analyst/SKILL.md) | 来源选择、数据口径和复核工作流 |

```text
figures/
├── fig1_timeline.png
├── fig2_revenue_structure.png
├── fig3_profitability_trajectory.png
├── fig4_efficiency_and_capital.png
└── fig5_roa_roe_origination.png
scripts/
├── validate_panel.py
└── analyze_and_plot.py
```

## 复现

使用 Python 3、NumPy 和 Matplotlib。在项目目录执行以下离线命令：

```bash
python3 scripts/validate_panel.py && python3 scripts/analyze_and_plot.py
```

第一条命令打印八项质量门执行结果。第二条命令再次校验面板，输出五张 300 dpi PNG、三张 LaTeX 三线表和事实清单。组间比较逐指标剔除缺失值，置换使用固定种子 2026。
