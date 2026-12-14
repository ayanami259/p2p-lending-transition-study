#!/usr/bin/env python3
"""重现五幅财务比较图、三张实证表与量化核验清单。"""

import math
import os
import struct

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from validate_panel import FIELDS, run_all_gates


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
FIG_DIR = os.path.join(BASE_DIR, "figures")
CSV_PATH = os.path.join(DATA_DIR, "panel_financials_2019_2025.csv")
SOURCES_PATH = os.path.join(DATA_DIR, "data_sources.md")
TABLE_PATH = os.path.join(DATA_DIR, "summary_tables.tex")
FACTS_PATH = os.path.join(DATA_DIR, "verified_facts.txt")

plt.rcParams["font.sans-serif"] = [
    "PingFang SC",
    "Heiti TC",
    "Songti SC",
    "Arial Unicode MS",
]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["savefig.dpi"] = 300
plt.rcParams["figure.dpi"] = 120

INSTITUTIONS = ["LendingClub", "Zopa", "Mybank", "Lufax", "Prosper"]
CN_NAMES = {
    "LendingClub": "LendingClub（美国）",
    "Zopa": "Zopa（英国）",
    "Mybank": "网商银行（中国）",
    "Lufax": "陆金所（中国）",
    "Prosper": "Prosper（美国）",
}
COLORS = {
    "LendingClub": "#2468A2",
    "Zopa": "#D17A22",
    "Mybank": "#2E8B57",
    "Lufax": "#B44343",
    "Prosper": "#7651A1",
}
YEARS = np.arange(2019, 2026)
DISPLAY_NAMES = {
    "LendingClub": "LendingClub", "Zopa": "Zopa", "Mybank": "网商银行",
    "Lufax": "陆金所", "Prosper": "Prosper",
}
RISK_NAMES = {
    "LendingClub": "LendingClub：Net Charge-off %",
    "Mybank": "网商银行：NPL %",
    "Lufax": "陆金所：DPD 90+ %",
    "Zopa": "Zopa：Cost of risk %",
}
MISSING_TOKENS = {"N/A", "—"}
SOURCE_NOTE = "资料来源：各机构 2019—2025 年经审计官方年报（SEC Form 10-K/20-F、Zopa ARA、网商银行年报）及公开监管文件。"
PERMUTATIONS = 10000
SEED = 2026
METRICS = {
    "nii_share": "净利息收入占比", "cir_pct": "成本收入比",
    "roa_pct": "ROA", "roe_pct": "ROE",
}
ROWS = []
PANEL = {name: {} for name in INSTITUTIONS}


def parse_number(value):
    """将 CSV 数值字段转为 float；空值与两类缺失标记统一返回 NaN。"""
    if value in MISSING_TOKENS:
        return np.nan
    return float(value)


def load_panel():
    raw_rows = run_all_gates(CSV_PATH, SOURCES_PATH)
    ROWS.clear()
    for records in PANEL.values():
        records.clear()
    for raw in raw_rows:
        row = {**raw, **{key: parse_number(raw[key]) for key in FIELDS[6:-1]}}
        row["year"] = int(raw["year"])
        row["missing"] = {key: raw[key] for key in FIELDS[6:-1] if raw[key] in MISSING_TOKENS}
        ROWS.append(row)
        PANEL[row["institution"]][row["year"]] = row


def value(name, year, field):
    return PANEL[name].get(year, {}).get(field, np.nan)


def series(name, field):
    return np.array([value(name, int(year), field) for year in YEARS], dtype=float)


def interest_share(name, year):
    revenue = value(name, year, "total_revenue")
    net_interest = value(name, year, "net_interest_income")
    if not (math.isfinite(revenue) and math.isfinite(net_interest)):
        return np.nan
    return net_interest / revenue * 100.0


def growth(name, field, start, end):
    first = value(name, start, field)
    last = value(name, end, field)
    assert math.isfinite(first) and math.isfinite(last)
    return (last / first - 1.0) * 100.0


def fmt_num(number, digits=2):
    if not math.isfinite(number):
        return "N/A"
    return f"{number:,.{digits}f}"


def fmt_pct(number, digits=2):
    if not math.isfinite(number):
        return "N/A"
    return f"{number:.{digits}f}\\%"


def fmt_text_pct(number, digits=2):
    if not math.isfinite(number):
        return "N/A"
    return f"{number:.{digits}f}%"


def fmt_pp(number, digits=2):
    return f"{number:+.{digits}f} 个百分点"


def style_axis(axis):
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    axis.grid(axis="y", color="#D9DEE5", linewidth=0.7, alpha=0.8)
    axis.set_axisbelow(True)


def add_source_note(fig, text, y=0.012):
    fig.text(0.5, y, text, ha="center", va="bottom", fontsize=8.5, color="#555555")


def save_figure(fig, filename):
    add_source_note(fig, SOURCE_NOTE)
    path = os.path.join(FIG_DIR, filename)
    fig.savefig(path, dpi=300, facecolor="white")
    plt.close(fig)
    return path


def plot_timeline():
    fig, ax = plt.subplots(figsize=(15.4, 8.2))
    fig.subplots_adjust(left=0.115, right=0.985, top=0.94, bottom=0.13)
    lanes = ["中国监管节点", "LendingClub", "Zopa", "网商银行", "陆金所", "Prosper"]
    positions = {name: (len(lanes) - 1 - index) * 1.5 for index, name in enumerate(lanes)}
    for name, y in positions.items():
        ax.hlines(y, 2014.75, 2025.35, color="#D8DEE7", linewidth=1.0, zorder=0)
    # 将时间接近的节点放在同一泳道的两侧，标注与节点仍准确对齐。
    events = [
        ("中国监管节点", 2015.55, "互联网金融指导意见", 0, 23),
        ("中国监管节点", 2016.65, "网络借贷暂行办法", 0, -23),
        ("中国监管节点", 2020.84, "在营 P2P 机构清零", -30, -23),
        ("中国监管节点", 2021.15, "单笔联合贷合作方\n出资不低于 30%", 5, 27),
        ("LendingClub", 2021.09, "收购 Radius Bank\n经营市场银行业务", 0, -25),
        ("LendingClub", 2025.0, "净利润 135.68 百万美元\n成本收入比 63.13%", -3, 24),
        ("Zopa", 2020.55, "获英国完整银行牌照", 0, -23),
        ("Zopa", 2025.0, "净利润 32.14 百万英镑\n成本收入比 38.73%", -3, 24),
        ("网商银行", 2015.47, "开业", 0, 22),
        ("网商银行", 2020.0, "存款突破千亿元", 0, -23),
        ("网商银行", 2025.0, "总资产突破 5,045 亿元", -3, 23),
        ("陆金所", 2020.83, "纽交所上市\n剥离存量 P2P 业务", -8, -24),
        ("陆金所", 2023.63, "2023—2024 转向 100% 担保\n2022—2023 财报后续重述", -22, 25),
        ("陆金所", 2025.0, "年度审计延迟", -3, 23),
        ("Prosper", 2019.0, "WebBank 放款\n全年放贷 27 亿美元", 0, 25),
        ("Prosper", 2022.0, "放贷达样本峰值\n33 亿美元", 0, -24),
        ("Prosper", 2025.0, "机构整贷占 94%\n停止房屋净值贷", -3, -24),
    ]
    lane_colors = {label: COLORS[name] for name, label in DISPLAY_NAMES.items()}
    for lane, x, label, dx, dy in events:
        y = positions[lane]
        color = lane_colors.get(lane, "#34495E")
        ax.scatter(x, y, s=48, color=color, edgecolor="white", linewidth=0.8, zorder=3)
        ax.annotate(
            label, (x, y), xytext=(dx, dy), textcoords="offset points",
            ha="center", va="center", fontsize=10, color="#243447",
            bbox={"boxstyle": "round,pad=0.31", "fc": "white", "ec": color, "lw": 0.8},
            arrowprops={"arrowstyle": "-", "color": color, "lw": 0.7},
        )
    ax.set_xlim(2014.72, 2025.91)
    ax.set_ylim(-1.05, max(positions.values()) + 0.97)
    ax.set_xticks(range(2015, 2026))
    ax.set_yticks(list(positions.values()), labels=lanes, fontsize=11)
    ax.tick_params(axis="y", length=0, pad=9)
    for spine in ax.spines.values():
        spine.set_visible(False)
    return save_figure(fig, "fig1_timeline.png")


def plot_revenue_structure():
    fig, ax = plt.subplots(figsize=(12.8, 6.45))
    fig.subplots_adjust(left=0.10, right=0.965, top=0.83, bottom=0.19)

    for name in INSTITUTIONS:
        shares = np.array([interest_share(name, year) for year in YEARS])
        ax.plot(YEARS, shares, color=COLORS[name], linewidth=2.2, marker="o",
                markersize=5.4, label=DISPLAY_NAMES[name])
        terminal_year = YEARS[np.flatnonzero(np.isfinite(shares))[-1]]
        terminal_share = interest_share(name, terminal_year)
        alignment = (9, 0) if terminal_year == 2025 else (10, -11)
        ax.annotate(f"{terminal_share:.2f}%", (terminal_year, terminal_share),
                    xytext=alignment, textcoords="offset points", va="center",
                    fontsize=10.5, color=COLORS[name])
    ax.set(xlim=(2018.78, 2025.63), ylim=(0, 116), xticks=YEARS,
           xlabel="报告年度", ylabel="净利息收入占总营收比重（%）")
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.025), ncol=5, frameon=False,
              borderaxespad=0, fontsize=10)
    style_axis(ax)
    add_source_note(fig, "注：缺失年度留白。Zopa 2022 年按披露原值计算。Prosper 总营收包含公允价值净变动。", 0.041)
    return save_figure(fig, "fig2_revenue_structure.png")


def plot_profitability():
    fig, axes = plt.subplots(3, 2, figsize=(14.7, 11.2))
    fig.subplots_adjust(left=0.085, right=0.92, top=0.88, bottom=0.095,
                        hspace=0.62, wspace=0.39)
    units = {"USD_M": "百万美元", "GBP_M": "百万英镑", "CNY_100M": "亿元人民币"}
    for ax, name in zip(axes.flat, INSTITUTIONS):
        revenue = series(name, "total_revenue")
        net_income = series(name, "net_income")
        first_row = PANEL[name][min(PANEL[name])]
        currency = units[first_row["currency"]]
        bars = ax.bar(YEARS, revenue, width=0.53, color="#7FA8C9", label="总营收（左轴）", zorder=2)
        ax.set(xticks=YEARS, xlim=(2018.42, 2025.58), ylim=(0, 1.35 * np.nanmax(revenue)))
        ax.set_ylabel(f"总营收（{currency}）", color="#355C7D")
        ax.tick_params(axis="y", labelcolor="#355C7D", labelsize=8.5)
        ax.tick_params(axis="x", labelsize=8.5)
        style_axis(ax)

        twin = ax.twinx()
        line, = twin.plot(YEARS, net_income, color="#B65215", marker="o", markersize=4.8,
                          linewidth=2.0, label="净利润（右轴）")
        lo, hi = min(0, np.nanmin(net_income)), max(0, np.nanmax(net_income))
        twin.set_ylim(lo - 0.10 * (hi - lo), hi + 0.35 * (hi - lo))
        twin.axhline(0, color="#8D98A4", linewidth=0.7, linestyle="--", zorder=0)
        twin.set_ylabel(f"净利润（{currency}）", color="#A64B00")
        twin.tick_params(axis="y", labelcolor="#A64B00", labelsize=8.5)
        twin.spines[["top", "left"]].set_visible(False)
        ax.set_title(f"{DISPLAY_NAMES[name]}  ·  {first_row['accounting_std']}", loc="left", pad=8)
    axes.flat[-1].axis("off")
    fig.legend(handles=[bars, line], loc="upper center", bbox_to_anchor=(0.5, 0.975),
               frameon=False, ncol=2, fontsize=11)
    add_source_note(fig, "注：金额均为机构本币原单位。Zopa 为合并税后净利润。陆金所 2025 年财务数据因年度审计延迟留空。", 0.040)
    return save_figure(fig, "fig3_profitability_trajectory.png")


def plot_efficiency_and_capital():
    fig, (left, right) = plt.subplots(1, 2, figsize=(15.5, 7.1))
    fig.subplots_adjust(left=0.065, right=0.966, top=0.73, bottom=0.26, wspace=0.23)
    left.set_title("（a）成本收入比", fontsize=13, loc="left", y=1.24)
    right.set_title("（b）资产质量与风险成本", fontsize=13, loc="left", y=1.24)
    plot_rate_series(left, "cir_pct", DISPLAY_NAMES)
    plot_rate_series(right, "npl_or_dpd_pct", RISK_NAMES)

    for axis in (left, right):
        axis.set(xticks=YEARS, xlabel="报告年度")
        axis.legend(loc="lower left", bbox_to_anchor=(0, 1.02), ncol=2,
                    frameon=False, fontsize=9.5, borderaxespad=0)
    left.set(xlim=(2018.8, 2025.83), ylim=(0, 245), ylabel="成本收入比（%）")
    right.set(xlim=(2018.8, 2025.2), ylim=(0, 8.8), ylabel="原生比率（%）")

    for name in ("Zopa", "Mybank", "LendingClub", "Prosper"):
        cir = value(name, 2025, "cir_pct")
        left.annotate(f"{cir:.2f}%", (2025, cir), xytext=(7, 0), textcoords="offset points",
                      fontsize=9.5, va="center", color=COLORS[name])

    add_source_note(fig, "注：CIR 分母为各机构总营收或营业收入。LendingClub、Zopa、Prosper 取运营费用；网商银行取业务及管理费；陆金所取不含减值的运营费用。", 0.103)
    add_source_note(fig, "资产质量口径：净核销率、五级分类不良率、90 天以上逾期率及风险成本率分别度量实际核销、分类余额、逾期余额及当期预期信用损失费用。", 0.068)
    return save_figure(fig, "fig4_efficiency_and_capital.png")


def plot_rate_series(axis, field, labels):
    for name, label in labels.items():
        axis.plot(YEARS, series(name, field), color=COLORS[name], linewidth=2,
                  marker="o", markersize=4.7, label=label, zorder=3)
    style_axis(axis)


def plot_roa_roe_origination():
    fig, (roa, roe, origination) = plt.subplots(1, 3, figsize=(16.5, 5.6))
    fig.subplots_adjust(left=0.065, right=0.97, top=0.77, bottom=0.25, wspace=0.30)
    for axis, field, title, unit in (
        (roa, "roa_pct", "（a）资产收益率", "ROA（%）"),
        (roe, "roe_pct", "（b）净资产收益率", "ROE（%）"),
    ):
        plot_rate_series(axis, field, DISPLAY_NAMES)
        axis.axhline(0, color="#7A8594", linewidth=0.9, linestyle="--")
        axis.set_title(title, loc="left", pad=10, fontsize=12.5)
        axis.set(ylabel=unit, xlim=(2018.72, 2025.28))
    for name, offset in (("LendingClub", -0.18), ("Prosper", 0.18)):
        origination.bar(YEARS + offset, series(name, "origination_volume"), width=0.33,
                        color=COLORS[name], label=name)
    origination.set_title("（c）美国平台年度放贷量", loc="left", pad=10, fontsize=12.5)
    origination.set(ylabel="放贷量（百万美元）", xlim=(2018.52, 2025.48), ylim=(0, 14500))
    style_axis(origination)
    for axis in (roa, roe, origination):
        axis.set(xticks=YEARS, xlabel="报告年度")
        axis.tick_params(axis="x", labelsize=9)
    fig.legend(*roa.get_legend_handles_labels(), loc="upper center",
               bbox_to_anchor=(0.5, 0.985), ncol=5, frameon=False, fontsize=10)
    add_source_note(fig, "注：ROA 有效观测 31 个，ROE 有效观测 21 个。Prosper 合并股东权益持续为负，ROE 记 N/A。柱形颜色沿用机构图例。", 0.070)
    return save_figure(fig, "fig5_roa_roe_origination.png")


def metric_values(records, field):
    numbers = [
        interest_share(row["institution"], row["year"]) if field == "nii_share" else row[field]
        for row in records
    ]
    values = np.array(numbers, dtype=float)
    return values[np.isfinite(values)]


def compare_regimes():
    bank = [
        row for row in ROWS if row["institution"] in {"Zopa", "Mybank"} or
        (row["institution"] == "LendingClub" and row["year"] >= 2021)
    ]
    nonbank = [
        row for row in ROWS if row["institution"] == "Prosper"
        or (row["institution"] == "Lufax" and row["year"] <= 2024)
        or (row["institution"] == "LendingClub" and row["year"] <= 2020)
    ]
    assert (len(bank), len(nonbank)) == (17, 15)

    rng = np.random.default_rng(SEED)
    cross_section = []
    for field, label in METRICS.items():
        left, right = (metric_values(group, field) for group in (bank, nonbank))
        n_left, n_right = len(left), len(right)
        difference = left.mean() - right.mean()
        se = np.sqrt(left.var(ddof=1) / n_left + right.var(ddof=1) / n_right)
        pool = np.concatenate((left, right))
        hits = 0
        for _ in range(PERMUTATIONS):
            shuffled = rng.permutation(pool)
            shuffled_diff = shuffled[:n_left].mean() - shuffled[n_left:].mean()
            if abs(shuffled_diff) >= abs(difference) - 1e-12:
                hits += 1
        cross_section.append({
            "label": label, "n_bank": n_left, "n_nonbank": n_right,
            "bank_mean": left.mean(), "nonbank_mean": right.mean(),
            "bank_median": np.median(left), "nonbank_median": np.median(right),
            "difference": difference, "welch_t": difference / se,
            "hits": hits, "p": (hits + 1) / (PERMUTATIONS + 1),
        })

    transitions = []
    for name, split_year in (("LendingClub", 2021), ("Zopa", 2023)):
        earlier = [row for year, row in PANEL[name].items() if year < split_year]
        later = [row for year, row in PANEL[name].items() if year >= split_year]
        for field, label in METRICS.items():
            left, right = (metric_values(group, field) for group in (earlier, later))
            before, after = left.mean(), right.mean()
            transitions.append({
                "institution": name, "label": label, "n_before": len(left), "n_after": len(right),
                "before": before, "after": after, "difference": after - before,
            })
    return cross_section, transitions


def tex_escape(text):
    return text.replace("_", r"\_")


def three_line_table(caption, label, layout, rows, notes):
    lines = [
        r"\begin{table}[htbp]", r"  \centering", rf"  \caption{{{caption}}}",
        rf"  \label{{{label}}}", r"  \footnotesize", r"  \setlength{\tabcolsep}{4pt}",
        r"  \renewcommand{\arraystretch}{0.87}", r"  \linespread{1.05}\selectfont",
        rf"  \begin{{tabular*}}{{\linewidth}}{{@{{\extracolsep{{\fill}}}}{layout}@{{}}}}",
        r"    \toprule", *rows, r"    \bottomrule", r"  \end{tabular*}",
        r"  \par\smallskip", rf"  \raggedright 注：{notes}\par", r"\end{table}", "",
    ]
    return "\n".join(lines)


def write_summary_tables(cross_section, transitions):
    newline = r" \\"
    core = [
        r"机构 & 年份 & 币种单位 & 总营收 & 净利息收入 & 净利润 & 总资产 & CIR（\%）" + newline,
        r"    \midrule",
    ]
    for name in INSTITUTIONS:
        for year in (2020, 2023, 2025):
            row = PANEL[name][year]
            fields = ["total_revenue", "net_interest_income", "net_income", "total_assets", "cir_pct"]
            cells = [DISPLAY_NAMES[name] if year == 2020 else "", str(year), tex_escape(row["currency"])]
            core.append(" & ".join(cells + [fmt_num(row[key]) for key in fields]) + newline)
        if name != INSTITUTIONS[-1]:
            core.append(r"    \addlinespace[2pt]")
    core_tex = three_line_table(
        "五家机构通用财务核心快照（2020、2023、2025 年）", "tab:core-snapshot", "lrlrrrrr", core,
        r"USD\_M、GBP\_M、CNY\_100M 分别表示百万美元、百万英镑、亿元人民币。CIR 为成本收入比。"
        r"N/A 表示未单列披露、年度审计延迟或分母无经济意义。陆金所 2025 年数据因年度审计延迟留空。",
    )

    capital = [r"机构 & 年份 & 客户存款 & 存款单位 & CET1（\%） & 风险指标口径 & 数值（\%）" + newline, r"    \midrule"]
    specs = {"LendingClub": r"Net Charge-off \%", "Zopa": r"Cost of risk \%", "Mybank": r"NPL \%"}
    for name, risk in specs.items():
        for year in range(2021, 2026):
            row = PANEL[name][year]
            cells = [
                DISPLAY_NAMES[name] if year == 2021 else "", str(year),
                fmt_num(row["customer_deposits"]), tex_escape(row["currency"]),
                fmt_num(row["cet1_or_car_pct"]), risk if year == 2021 else "",
                fmt_num(row["npl_or_dpd_pct"]),
            ]
            capital.append(" & ".join(cells) + newline)
        if name != "Mybank":
            capital.append(r"    \addlinespace[2pt]")
    capital_tex = three_line_table(
        "持牌银行组的客户存款、CET1 与原生风险指标", "tab:bank-capital", "lrrlrlr", capital,
        r"LendingClub 采摊余成本持有贷款净核销率，网商银行采五级分类不良率。"
        r"Zopa 的 Cost of risk 为净预期信用损失费用占月均毛贷款余额的比例。"
        r"集团年报披露 2025 年末 CET1 资本额 483.39 百万英镑，完整比率另见 Pillar 3 报告。",
    )

    tests = [
        r"\multicolumn{7}{@{}l}{\textbf{Panel A\quad 持牌银行与非银机构的组间比较}}" + newline,
        r"指标 & 持牌 $n$ & 持牌均值/中位 & 非银 $n$ & 非银均值/中位 & 均值差与 $t$ & 置换 $p$" + newline,
        r"    \midrule",
    ]
    for stat in cross_section:
        tests.append(
            f"{stat['label']} & {stat['n_bank']} & {stat['bank_mean']:.2f} / {stat['bank_median']:.2f} & "
            f"{stat['n_nonbank']} & {stat['nonbank_mean']:.2f} / {stat['nonbank_median']:.2f} & "
            f"{stat['difference']:+.2f} / {stat['welch_t']:+.2f} & {stat['p']:.6f}" + newline
        )
    tests.extend([
        r"    \midrule", r"\multicolumn{7}{@{}l}{\textbf{Panel B\quad 获牌及经营阶段的前后对照}}" + newline,
        r"指标 & 前期 $n$ & 前期均值 & 后期 $n$ & 后期均值 & 均值变动 & {}" + newline,
        r"    \midrule",
    ])
    for row in transitions:
        if row["label"] == next(iter(METRICS.values())):
            phase = ("LendingClub：2019—2020 年与 2021—2025 年"
                     if row["institution"] == "LendingClub"
                     else "Zopa：2020—2022 年与 2023—2025 年")
            tests.append(r"\multicolumn{7}{@{}l}{" + phase + "}" + newline)
        tests.append(
            f"{row['label']} & {row['n_before']} & {row['before']:.2f} & "
            f"{row['n_after']} & {row['after']:.2f} & {row['difference']:+.2f} & {{}}" + newline
        )
    tests_tex = three_line_table(
        "持牌银行化与非银路径的组间检验及阶段对照", "tab:regime-tests", "lrrrrrr", tests,
        r"各率值以百分数计，均值差和变动为百分点。Panel A 按指标剔除缺失值，差值为持牌减非银。"
        r"Welch $t$ 使用不等方差标准误。双侧置换以绝对均值差为统计量，随机抽取 10,000 次（种子 2026），"
        r"$p=(b+1)/(10\,000+1)$，$b$ 为达到或超过观测统计量的次数。"
        r"Panel B 为后期减前期的有符号百分点差，仅报告描述统计。",
    )
    with open(TABLE_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join((core_tex, capital_tex, tests_tex)))


def write_verified_facts(cross_section, transitions):
    out = [
        "2019—2025 年财务面板量化核验清单",
        f"{len(ROWS)} 条机构—年度记录，{len(INSTITUTIONS)} 家机构。"
        "— 表示结构性不适用；N/A 表示未披露、审计延迟或分母无经济意义。",
    ]
    fields = {
        "total_revenue": "总营收", "net_interest_income": "净利息收入",
        "net_income": "净利润", "total_assets": "总资产", "customer_deposits": "客户存款",
        "origination_volume": "放贷量", "cir_pct": "CIR", "roa_pct": "ROA", "roe_pct": "ROE",
        "npl_or_dpd_pct": "原生风险率", "cet1_or_car_pct": "CET1",
    }
    for name in INSTITUTIONS:
        out.extend(["", f"[{DISPLAY_NAMES[name]}] {RISK_NAMES.get(name, '原生风险率 N/A')}"])
        for year, row in PANEL[name].items():
            line = [f"{year}（{row['currency']}）"]
            for key, label in fields.items():
                formatter = fmt_text_pct if key.endswith("_pct") else fmt_num
                display = row["missing"].get(key) or formatter(row[key])
                line.append(f"{label}={display}")
            line.append(f"净利息收入占比={fmt_text_pct(interest_share(name, year))}")
            out.append("｜".join(line))
        valid = [row for row in PANEL[name].values() if math.isfinite(row["total_revenue"])]
        start, end = valid[0]["year"], valid[-1]["year"]
        out.append(
            f"{start}→{end}：营收增幅 {growth(name, 'total_revenue', start, end):.2f}%；"
            f"净利绝对变化 {valid[-1]['net_income'] - valid[0]['net_income']:+.2f}；"
            f"净利息收入占比变化 {fmt_pp(interest_share(name, end) - interest_share(name, start))}。"
        )
        for key in ("roa_pct", "roe_pct", "origination_volume"):
            values = metric_values(valid, key)
            if values.size:
                out.append(f"{fields[key]}：有效 {values.size} 点，范围 {fmt_num(values.min())} 至 {fmt_num(values.max())}；均值 {fmt_num(values.mean())}。")
    out.extend([
        "", "Zopa 2025：CET1 资本额 483.39、总资本资源 636.49（百万英镑）；完整 CET1 比率另见 Pillar 3。",
        "Zopa 税前利润（百万英镑）：2023=10.80，2024=28.80，2025=42.60；2025 基础税前利润 65.00。",
        "Prosper 机构整贷占比：2023=89%，2024=92%，2025=94%；负权益年份 ROE 记 N/A。",
    ])
    for field in ("roa_pct", "roe_pct"):
        numbers = metric_values(ROWS, field)
        out.append(f"{fields[field]} 全样本：有效 {numbers.size} 点，范围 {numbers.min():.2f}% 至 {numbers.max():.2f}%。")
    for name in ("LendingClub", "Prosper"):
        out.append(
            f"{name} 放贷量（百万美元）：2022→2024 变化 {growth(name, 'origination_volume', 2022, 2024):+.2f}%；"
            f"2024→2025 变化 {growth(name, 'origination_volume', 2024, 2025):+.2f}%。"
        )
    out.append("网商银行 2024→2025：营收变化 " +
               f"{growth('Mybank', 'total_revenue', 2024, 2025):+.2f}%，净利润变化 {growth('Mybank', 'net_income', 2024, 2025):+.2f}%。")
    out.extend(["", "[表 4-3 Panel A] 持牌 17 条，非银 15 条。10,000 次双侧置换，seed=2026。"])
    out.extend(regime_line(row) for row in cross_section)
    out.extend(["", "[表 4-3 Panel B] LendingClub 2019—2020 / 2021—2025；Zopa 2020—2022 / 2023—2025。"])
    for row in transitions:
        out.append(
            f"{row['institution']} {row['label']}｜前期 n={row['n_before']}，均值={row['before']:.2f}；"
            f"后期 n={row['n_after']}，均值={row['after']:.2f}；变动={row['difference']:+.2f} 个百分点"
        )
    with open(FACTS_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(out) + "\n")


def regime_line(row):
    return (
        f"{row['label']}｜持牌 n={row['n_bank']}，均值={row['bank_mean']:.2f}，中位={row['bank_median']:.2f}；"
        f"非银 n={row['n_nonbank']}，均值={row['nonbank_mean']:.2f}，中位={row['nonbank_median']:.2f}；"
        f"差={row['difference']:+.2f}，Welch t={row['welch_t']:+.2f}，"
        f"置换 p={row['p']:.6f}（{row['hits'] + 1}/{PERMUTATIONS + 1}）"
    )


def validate_outputs(figures):
    for path in [*figures, TABLE_PATH, FACTS_PATH]:
        assert os.path.getsize(path) > 1000, f"输出文件异常为空：{path}"
    for path in figures:
        with open(path, "rb") as handle:
            signature = handle.read(8)
            assert signature == b"\x89PNG\r\n\x1a\n", f"不是 PNG：{path}"
            dpi = None
            while True:
                length, chunk = struct.unpack(">I4s", handle.read(8))
                if chunk == b"IHDR":
                    width, height = struct.unpack(">II", handle.read(8))
                    assert min(width, height) >= 1000, f"尺寸低于 1000 px：{path}"
                    handle.seek(length - 8 + 4, os.SEEK_CUR)
                elif chunk == b"pHYs":
                    x, y, unit = struct.unpack(">IIB", handle.read(length))
                    assert unit == 1 and x == y and round(x * 0.0254) == 300, f"分辨率应为 300 dpi：{path}"
                    dpi = x * 0.0254
                    break
                elif chunk in (b"IDAT", b"IEND"):
                    break
                else:
                    handle.seek(length + 4, os.SEEK_CUR)
            assert dpi is not None, f"PNG 缺少分辨率元数据：{path}"
            print(f"{os.path.basename(path)} · {width}×{height} px · {dpi:.2f} dpi")


def main():
    load_panel()
    cross_section, transitions = compare_regimes()
    os.makedirs(FIG_DIR, exist_ok=True)
    figures = [
        plot_timeline(), plot_revenue_structure(), plot_profitability(),
        plot_efficiency_and_capital(), plot_roa_roe_origination(),
    ]
    write_summary_tables(cross_section, transitions)
    write_verified_facts(cross_section, transitions)
    validate_outputs(figures)
    for row in cross_section:
        print(regime_line(row))
    print("已生成 5 张图、3 张表与量化核验清单。")


if __name__ == "__main__":
    main()
