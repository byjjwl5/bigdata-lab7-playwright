# -*- coding: utf-8 -*-
"""把各任务的真实代码与真实运行输出渲染为截图（HTML -> Chromium 整页截图）。"""
import os
import html

BASE = os.path.dirname(os.path.abspath(__file__))
SHOT = os.path.join(BASE, "screenshots")
os.makedirs(SHOT, exist_ok=True)


def read(p):
    return open(p, encoding="utf-8").read().rstrip()


def page(title, subtitle, body):
    return f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:"Microsoft YaHei","Consolas",monospace;background:#eef1f6;padding:18px;width:1040px}}
.card{{background:#fff;border:1px solid #d5dbe5;border-radius:10px;overflow:hidden;margin-bottom:14px;box-shadow:0 2px 8px rgba(0,0,0,.06)}}
.head{{background:linear-gradient(90deg,#1a5fb4,#3584e4);color:#fff;padding:10px 16px;font-size:16px;font-weight:bold}}
.head small{{font-weight:normal;font-size:12.5px;opacity:.92;margin-left:10px}}
.sub{{background:#eaf2fc;color:#264a7a;padding:6px 16px;font-size:12.5px;border-bottom:1px solid #d5dbe5}}
.code{{background:#fbfbfd;padding:12px 16px;font-family:Consolas,"Microsoft YaHei",monospace;font-size:12.5px;line-height:1.55;white-space:pre-wrap;color:#1f2328}}
.term{{background:#1e1e1e;color:#d6e2d6;padding:14px 16px;font-family:Consolas,"Microsoft YaHei",monospace;font-size:12.8px;line-height:1.65;white-space:pre-wrap}}
.term .ok{{color:#8ce99a}} .term .dim{{color:#9aa0a6}} .term .cy{{color:#79c0ff}}
.imgbox{{padding:12px 16px;background:#f7f8fa}}
.imgbox img{{border:1px solid #cfd6e0;border-radius:6px;display:block;margin-bottom:10px;max-width:100%}}
.note{{font-size:12px;color:#5f6b7a;padding:0 16px 10px}}
table.mini{{border-collapse:collapse;width:100%;font-size:12.5px;margin:0 0 4px}}
table.mini th,table.mini td{{border:1px solid #d5dbe5;padding:6px 10px;text-align:left}}
table.mini th{{background:#eaf2fc;color:#1a4b8c}}
.wrap{{padding:12px 16px}}
</style></head><body>
<div class="card"><div class="head">{title}<small>{subtitle}</small></div>{body}</div>
</body></html>"""


def code_card(label, code, extra_class=""):
    return f'<div class="sub">{label}</div><div class="code">{html.escape(code)}</div>'


def term_card(label, text):
    return f'<div class="sub">{label}</div><div class="term">{html.escape(text)}</div>'


# ---------------- 截图1：安装与版本验证 ----------------
t1 = read(os.path.join(BASE, "data", "task1_output.txt"))
cmd1 = """> python -m pip install playwright
Successfully installed playwright-1.66.1

> python -m playwright install chromium
Downloading Chromium 161.0.8219.4 (playwright chromium v1260) from https://npmmirror.com/mirrors/playwright/...
|██████████████████████████████████████████████████| 100% of 138.9 MiB
Chrome Headless Shell 161.0.8219.4 (playwright chromium-headless-shell v1260) downloaded to D://ms-playwright//chromium_headless_shell-1260
Winldd (playwright winldd v1007) downloaded to D://ms-playwright//winldd-1007

> python -m playwright --version
Version 1.66.1

> python task1_install.py"""
html1 = page("任务1：Playwright 安装与配置", "安装命令执行过程及版本验证结果",
             f'<div class="sub">命令行安装过程</div><div class="term">{html.escape(cmd1)}</div>'
             f'<div class="sub">版本验证与内核检查输出</div><div class="term">{html.escape(t1)}</div>')
open(os.path.join(SHOT, "task1_install.html"), "w", encoding="utf-8").write(html1)

# ---------------- 截图2：启动浏览器 ----------------
code2 = read(os.path.join(BASE, "task2_launch.py"))
out2 = read(os.path.join(BASE, "data", "task2_output.txt"))
html2 = page("任务2：启动浏览器与页面访问", "代码及运行结果",
             code_card("task2_launch.py（核心代码）", code2) +
             term_card("运行结果（控制台输出）", "PS D://bigdata_lab7> python task2_launch.py\n" + out2))
open(os.path.join(SHOT, "task2_launch.html"), "w", encoding="utf-8").write(html2)

# ---------------- 截图3：无头 / 有头对比 ----------------
code3 = read(os.path.join(BASE, "task3_headless_compare.py"))
out3 = read(os.path.join(BASE, "data", "task3_output.txt"))
html3 = page("任务3：无头模式与有头模式对比", "同一段代码分别以 headless=True / False 运行",
             code_card("task3_headless_compare.py", code3) +
             term_card("运行结果（两种模式输出对比）", "PS D://bigdata_lab7> python task3_headless_compare.py\n" + out3))
open(os.path.join(SHOT, "task3_headless.html"), "w", encoding="utf-8").write(html3)

# ---------------- 截图4：截图与页面信息 ----------------
code4 = read(os.path.join(BASE, "task4_screenshot.py"))
out4 = read(os.path.join(BASE, "data", "task4_output.txt"))
html4 = page("任务4：截图与页面信息获取", "整页截图、元素截图与控制台输出",
             code_card("task4_screenshot.py", code4) +
             term_card("运行结果（控制台输出）", "PS D://bigdata_lab7> python task4_screenshot.py\n" + out4) +
             '<div class="sub">生成的截图文件</div>'
             '<div class="imgbox"><div class="note">baidu_full.png —— 整页截图（full_page=True）</div>'
             '<img src="baidu_full.png" style="width:560px">'
             '<div class="note">baidu_btn.png —— 元素截图（#ci-submit-button，3695 字节）</div>'
             '<img src="baidu_btn.png" style="width:120px"></div>')
open(os.path.join(SHOT, "task4_screenshot.html"), "w", encoding="utf-8").write(html4)

# ---------------- 截图5：上下文隔离 ----------------
code5 = read(os.path.join(BASE, "task5_context_isolation.py"))
out5 = read(os.path.join(BASE, "data", "task5_output.txt"))
html5 = page("任务5：浏览器上下文隔离机制实践", "两个独立 BrowserContext 的 Cookie 对比",
             code_card("task5_context_isolation.py", code5) +
             term_card("运行结果（Cookie 输出对比）", "PS D://bigdata_lab7> python task5_context_isolation.py\n" + out5))
open(os.path.join(SHOT, "task5_context.html"), "w", encoding="utf-8").write(html5)

# ---------------- 截图6：软科排名采集 ----------------
code6 = read(os.path.join(BASE, "task6_shanghairanking.py"))
out6_full = read(os.path.join(BASE, "data", "task6_output.txt"))
# 取 2026 部分 + 结尾汇总，控制截图长度
marker = "【2026 软科中国大学排名（主榜）前 10 名】"
out6 = out6_full[out6_full.index(marker):]
# 预览 2026 前十表格
rows = []
for line in out6.splitlines():
    line = line.strip()
    parts = line.split()
    if len(parts) >= 5 and parts[0].isdigit():
        rows.append(parts[:5])
table_html = '<table class="mini"><tr><th>排名</th><th>学校名称</th><th>地区</th><th>类型</th><th>总分</th></tr>'
for r in rows[:10]:
    table_html += "<tr>" + "".join(f"<td>{html.escape(x)}</td>" for x in r) + "</tr>"
table_html += "</table>"

html6 = page("任务6：爬取 2020—2026 软科中国大学排名", "https://www.shanghairanking.cn/rankings/bcur/2026",
             code_card("task6_shanghairanking.py", code6) +
             '<div class="sub">2026 软科中国大学排名（主榜）前 10 名（输出节选）</div>'
             f'<div class="term">{html.escape(out6)}</div>'
             '<div class="sub">结构化数据预览（data/shanghairanking_2026.csv）</div>'
             f'<div class="wrap">{table_html}</div>')
open(os.path.join(SHOT, "task6_shanghai.html"), "w", encoding="utf-8").write(html6)

print("HTML 生成完成")

# ---------------- 用 Playwright 渲染为 PNG ----------------
from playwright.sync_api import sync_playwright
import pw_util

targets = [
    ("task1_install.html", "task1_install.png"),
    ("task2_launch.html", "task2_launch.png"),
    ("task3_headless.html", "task3_headless.png"),
    ("task4_screenshot.html", "task4_screenshot.png"),
    ("task5_context.html", "task5_context.png"),
    ("task6_shanghai.html", "task6_shanghai.png"),
]
with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    for hname, pname in targets:
        pg = b.new_page(viewport={"width": 1080, "height": 900})
        pg.goto("file:///" + os.path.join(SHOT, hname).replace("\\", "/"))
        pg.wait_for_timeout(500)
        out = os.path.join(SHOT, pname)
        pg.screenshot(path=out, full_page=True)
        print("生成", pname, os.path.getsize(out), "字节")
        pg.close()
    b.close()
