#!/usr/bin/env python3
"""检查面板结构、来源绑定、缺失语义和指标单位。"""

import csv
import os
import re
import sys


FIELDS = (
    "institution", "country", "track", "year", "currency", "accounting_std",
    "total_revenue", "net_interest_income", "fee_other_income", "net_income",
    "total_assets", "customer_deposits", "origination_volume", "cir_pct",
    "roa_pct", "roe_pct", "npl_or_dpd_pct", "cet1_or_car_pct", "source_id",
)
NUMERIC_FIELDS = FIELDS[6:-1]
INSTITUTION_FIELDS = {
    "LendingClub": ("US", "持牌数字银行化", "USD_M", "US GAAP", 2019),
    "Zopa": ("UK", "持牌数字银行化", "GBP_M", "IFRS", 2020),
    "Mybank": ("CN", "互联网小贷升级持牌银行参照", "CNY_100M", "CAS", 2020),
    "Lufax": ("CN", "非银重担保助贷转型", "CNY_100M", "IFRS", 2019),
    "Prosper": ("US", "存续非银撮合对照", "USD_M", "US GAAP", 2019),
}
MISSING = {"—", "N/A"}
DECIMAL = re.compile(r"-?[0-9]+(?:\.[0-9]+)?")
SOURCE_ROW = re.compile(r"^\|\s*`([A-Z][A-Z0-9_]+)`\s*\|\s*[^|\s][^|]*\|", re.M)
# 元数据使用白名单；来源标识也不得携带个人字段、联系方式或学校及任课信息。
PRIVATE = re.compile(
    r"\u56db\u5ddd\u5927\u5b66|\u80e1\u5927\u88df|"
    r"\u5b66\u53f7|\u59d3\u540d|\u8eab\u4efd\u8bc1|"
    r"\x53\x43\x55_TITLE|STUDENT_?(?:NAME|ID)|[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|"
    r"(?<!\d)1[3-9]\d{9}(?!\d)|(?<!\d)\d{17}[0-9Xx](?!\w)",
    re.I,
)
PERCENT_LIMITS = {
    "cir_pct": (5, 300), "roa_pct": (-100, 100), "roe_pct": (-200, 200),
    "npl_or_dpd_pct": (0, 100), "cet1_or_car_pct": (2, 100),
}
# 年报和面板已有真实的小于 1% 观测。锁定这些百分数以识别再次除以 100 的错误。
SMALL_PERCENTAGES = {
    "roa_pct": {
        ("LendingClub", 2019): -0.90, ("LendingClub", 2021): 0.40,
        ("LendingClub", 2023): 0.50, ("LendingClub", 2024): 0.50,
        ("Zopa", 2022): -0.98, ("Zopa", 2023): 0.91,
        ("Zopa", 2024): 0.37, ("Zopa", 2025): 0.48,
        ("Mybank", 2020): 0.57, ("Mybank", 2021): 0.57,
        ("Mybank", 2022): 0.82, ("Mybank", 2023): 0.94,
        ("Mybank", 2024): 0.69, ("Mybank", 2025): 0.68,
        ("Lufax", 2023): 0.33,
    },
    "npl_or_dpd_pct": {("LendingClub", 2021): 0.50, ("Lufax", 2019): 0.80},
}


def require(condition, gate, details):
    if not condition:
        raise AssertionError(f"Gate {gate} FAIL · {details}")


def run_all_gates(csv_path, sources_path):
    """逐项核验；在首个错误处抛出 AssertionError。"""
    require(os.path.isfile(csv_path), 1, "面板文件不存在")
    with open(csv_path, encoding="utf-8-sig", newline="") as handle:
        try:
            reader = csv.reader(handle, strict=True)
            header = next(reader, [])
            records = list(reader)
        except csv.Error as error:
            raise AssertionError(f"Gate 1 FAIL · CSV 结构无法解析：{error}") from error
    require(tuple(header) == FIELDS and len(records) == 33, 1, "要求固定列序、19 列、33 条观测")
    require(all(len(record) == len(FIELDS) for record in records), 1, "数据行列数不一致")
    rows = [dict(zip(FIELDS, record)) for record in records]
    print("Gate 1 PASS · Schema 与 33 条观测")

    expected_keys = set()
    for name, metadata in INSTITUTION_FIELDS.items():
        first_year = metadata[-1]
        expected_keys.update((name, str(year)) for year in range(first_year, 2026))
    keys = [(row["institution"], row["year"]) for row in rows]
    require(set(keys) == expected_keys and len(set(keys)) == len(keys), 2, "机构与年份缺失、重复或超出枚举")
    for row in rows:
        name = row["institution"]
        metadata = tuple(row[key] for key in ("country", "track", "currency", "accounting_std"))
        require(metadata == INSTITUTION_FIELDS[name][:-1], 2, f"{name} 的国家、轨道、币种或准则不匹配")
    print("Gate 2 PASS · 机构、年份及元数据枚举")

    for row in rows:
        for key in NUMERIC_FIELDS:
            value = row[key]
            require(value in MISSING or DECIMAL.fullmatch(value), 3, f"{row['institution']} {row['year']} {key}: {value!r}")
    print("Gate 3 PASS · 十进制格式与缺失标记")

    require(os.path.isfile(sources_path), 4, "来源台账不存在")
    with open(sources_path, encoding="utf-8-sig") as handle:
        registered = SOURCE_ROW.findall(handle.read())
    source_ids = set(registered)
    require(bool(source_ids) and len(source_ids) == len(registered), 4, "来源登记为空或有重复")
    for row in rows:
        ids = row["source_id"].split("|")
        require(all(source and source in source_ids for source in ids), 4,
                f"{row['institution']} {row['year']} 来源未登记: {row['source_id']!r}")
    print("Gate 4 PASS · CSV 来源与台账精确绑定")

    bank_only = ("customer_deposits", "cet1_or_car_pct")
    for row in rows:
        nonbank = row["institution"] in {"Lufax", "Prosper"} or (
            row["institution"] == "LendingClub" and row["year"] in {"2019", "2020"}
        )
        if nonbank:
            require(all(row[key] == "—" for key in bank_only), 5,
                    f"{row['institution']} {row['year']} 存款与资本应为结构性不适用")
    print("Gate 5 PASS · 非银存款、资本字段")

    keyed_rows = dict(zip(keys, rows))
    late = keyed_rows[("Lufax", "2025")]
    require(all(late[key] == ("—" if key in bank_only else "N/A") for key in NUMERIC_FIELDS),
            6, "陆金所 2025 观测的缺失标记不匹配")
    print("Gate 6 PASS · 陆金所 2025 年缺失语义")

    anchors = {
        "2024": ("4710.35", "213.14", "31.66", "2.30"),
        "2025": ("5045.88", "205.63", "32.93", "2.19"),
    }
    anchor_fields = ("total_assets", "total_revenue", "net_income", "npl_or_dpd_pct")
    for year, values in anchors.items():
        for key, expected in zip(anchor_fields, values):
            require(keyed_rows[("Mybank", year)][key] == expected, 7, f"网商银行 {year} {key} 应为 {expected}")
    print("Gate 7 PASS · 网商银行 8 个核心锚点")

    for row in rows:
        identity = (row["institution"], int(row["year"]))
        for key, (lower, upper) in PERCENT_LIMITS.items():
            reference = SMALL_PERCENTAGES.get(key, {}).get(identity)
            if reference is None and row[key] in MISSING:
                continue
            require(row[key] not in MISSING, 8, f"{identity} {key} 缺少已登记百分数")
            number = float(row[key])
            require(lower <= number <= upper, 8, f"{identity} {key} 超出百分数值域")
            require(number == reference if reference is not None else abs(number) >= 1,
                    8, f"{identity} {key} 百分数单位异常: {row[key]}")
        for field in (*FIELDS[:6], "source_id"):
            require(not PRIVATE.search(row[field]), 8, f"{identity} 的 {field} 含隐私标记")
    print("Gate 8 PASS · 百分数量级、低于 1% 的已知值与隐私")
    return rows


if __name__ == "__main__":
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = os.path.join(base, "data")
    if len(sys.argv) not in (1, 3):
        raise SystemExit("用法：python3 scripts/validate_panel.py [面板 CSV 来源台账]")
    paths = sys.argv[1:] or [
        os.path.join(data, "panel_financials_2019_2025.csv"),
        os.path.join(data, "data_sources.md"),
    ]
    run_all_gates(*paths)
