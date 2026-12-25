# -*- coding: utf-8 -*-
"""任务6：实例——爬取 2020—2026 软科中国大学排名
页面：https://www.shanghairanking.cn/rankings/bcur/{year}
排名字段：排名、学校名称、地区、类型、总分。
表格由 JavaScript 动态渲染：先等 table 出现，再等 tbody 首行有数据，
然后用 page.evaluate 批量提取；最终保存为 UTF-8-SIG 编码的 CSV。
"""
import os
import csv
import time
import pw_util
from playwright.sync_api import sync_playwright

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

YEARS = list(range(2020, 2027))

EXTRACT_JS = """
() => Array.from(document.querySelectorAll('table tbody tr')).map(tr => {
  const td = tr.querySelectorAll('td');
  if (td.length < 5) return null;
  const clean = s => (s || '').split('\\n')[0].trim();
  return {
    rank: td[0].innerText.trim(),
    school: clean(td[1].innerText),
    region: td[2].innerText.trim(),
    type: td[3].innerText.trim(),
    score: td[4].innerText.trim()
  };
}).filter(x => x && x.rank && x.school)
"""

all_rows = []      # 2020-2026 每年前 10 名
full_2026 = []     # 2026 完整列表

with sync_playwright() as p:
    browser = pw_util.launch(p, headless=True)
    print("=" * 78)
    print("任务6：爬取 2020—2026 软科中国大学排名（主榜）")
    print("=" * 78)

    for year in YEARS:
        url = f"https://www.shanghairanking.cn/rankings/bcur/{year}"
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        try:
            pw_util.goto(page, url)
            page.wait_for_selector("table", timeout=30000)
            page.wait_for_function("() => document.querySelectorAll('table tbody tr').length > 0", timeout=30000)
            data = page.evaluate(EXTRACT_JS)
        finally:
            page.close()

        top10 = data[:10]
        print(f"\n【{year} 软科中国大学排名（主榜）前 10 名】 页面共提取 {len(data)} 条")
        for d in top10:
            print(f"  {d['rank']:>2}  {d['school']:<12} {d['region']:<4} {d['type']:<4} {d['score']}")
            all_rows.append([year, d["rank"], d["school"], d["region"], d["type"], d["score"]])
        if year == 2026:
            full_2026 = data
        time.sleep(1)

    browser.close()

# 保存 2020—2026 前 10 名汇总
out1 = os.path.join(DATA_DIR, "shanghairanking_2020_2026_top10.csv")
with open(out1, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["年份", "排名", "学校名称", "地区", "类型", "总分"])
    w.writerows(all_rows)

# 保存 2026 完整列表
out2 = os.path.join(DATA_DIR, "shanghairanking_2026.csv")
with open(out2, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["排名", "学校名称", "地区", "类型", "总分"])
    for d in full_2026:
        w.writerow([d["rank"], d["school"], d["region"], d["type"], d["score"]])

print("\n" + "=" * 78)
print(f"采集完成：2020-2026 每年前 10 名共 {len(all_rows)} 条 -> {out1}")
print(f"2026 完整列表共 {len(full_2026)} 条 -> {out2}")
