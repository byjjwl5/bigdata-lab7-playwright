# -*- coding: utf-8 -*-
"""任务3：无头模式与有头模式对比
同一段访问逻辑分别以 headless=True 与 headless=False 运行，对比启动耗时与输出。
"""
import time
import pw_util
from playwright.sync_api import sync_playwright


def run(headless: bool):
    label = "无头模式 headless=True " if headless else "有头模式 headless=False"
    t0 = time.perf_counter()
    with sync_playwright() as p:
        browser = pw_util.launch(p, headless=headless)
        launch_ms = (time.perf_counter() - t0) * 1000
        page = browser.new_page()
        pw_util.goto(page, "https://www.baidu.com")
        print(f"[{label}] 启动耗时 {launch_ms:7.1f} ms | 标题：{page.title()} | URL：{page.url}")
        browser.close()


if __name__ == "__main__":
    print("=" * 72)
    print("任务3：无头模式与有头模式对比（同一段代码，仅 headless 参数不同）")
    print("=" * 72)
    run(headless=True)
    run(headless=False)
    print("结论：两种模式 API 行为一致，均能正常访问并输出标题与 URL；")
    print("      无头模式不显示窗口、启动更快，适合服务器批量采集；")
    print("      有头模式显示浏览器窗口，适合调试定位、课堂演示。")
