# -*- coding: utf-8 -*-
"""任务2：启动浏览器并访问页面
使用 Playwright 同步 API 启动 Chromium，访问百度首页，输出页面标题与当前 URL。
"""
import pw_util
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # headless=False 为有头模式，能看到浏览器窗口；这里为便于批量运行用无头模式
    browser = pw_util.launch(p, headless=True)
    page = browser.new_page()          # 在默认上下文中新建页面
    pw_util.goto(page, "https://www.baidu.com")
    print("页面标题：", page.title())
    print("当前URL：", page.url)
    print("浏览器版本：", browser.version)
    browser.close()
