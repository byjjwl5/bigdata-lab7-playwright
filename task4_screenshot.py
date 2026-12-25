# -*- coding: utf-8 -*-
"""任务4：页面截图与页面信息获取
整页截图（full_page=True）、元素截图，并读取标题、URL、HTML 源码长度。
"""
import os
import pw_util
from playwright.sync_api import sync_playwright

SHOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(SHOT_DIR, exist_ok=True)

with sync_playwright() as p:
    browser = pw_util.launch(p, headless=True)
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    pw_util.goto(page, "https://www.baidu.com")
    try:
        page.wait_for_load_state("networkidle", timeout=8000)
    except Exception:
        pass
    page.wait_for_timeout(1500)

    # 1. 整页截图
    full_path = os.path.join(SHOT_DIR, "baidu_full.png")
    page.screenshot(path=full_path, full_page=True)
    print("整页截图：", full_path, f"({os.path.getsize(full_path)} 字节)")

    # 2. 页面信息
    print("页面标题：", page.title())
    print("当前URL：", page.url)
    print("页面源码长度：", len(page.content()))

    # 3. 元素截图：先 count() 确认选择器命中，再用第一个命中的选择器
    candidates = ["#ci-submit-button", "button:has-text('百度一下')", "#chat-submit-button", "#su"]
    btn, used = None, None
    for sel in candidates:
        loc = page.locator(sel)
        cnt = loc.count()
        print(f"选择器 {sel:<28} 命中数量：{cnt}")
        if cnt > 0 and btn is None:
            btn, used = loc.first, sel
    if btn is not None:
        btn_path = os.path.join(SHOT_DIR, "baidu_btn.png")
        btn.screenshot(path=btn_path)
        print("元素截图：", btn_path, f"({os.path.getsize(btn_path)} 字节)，使用的选择器：{used}")
    else:
        print("未找到可截图的按钮元素")
    browser.close()
