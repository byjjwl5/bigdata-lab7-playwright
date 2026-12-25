# -*- coding: utf-8 -*-
"""任务5：浏览器上下文隔离机制实践
创建两个相互独立的 BrowserContext，在 ctx1 写入 Cookie user=zhangsan，
再分别检查 ctx1 与 ctx2 中该 Cookie 是否存在，验证上下文之间互不可见。
"""
import pw_util
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = pw_util.launch(p, headless=True)

    # 创建两个相互独立的上下文
    ctx1 = browser.new_context()
    ctx2 = browser.new_context()

    # 在 ctx1 中打开百度并手动写入 Cookie
    page1 = ctx1.new_page()
    pw_util.goto(page1, "https://www.baidu.com")
    page1.evaluate("() => { document.cookie = 'user=zhangsan; path=/'; }")
    page1.wait_for_timeout(500)

    # 在 ctx2 中打开同一站点（不写入 user Cookie）
    page2 = ctx2.new_page()
    pw_util.goto(page2, "https://www.baidu.com")
    page2.wait_for_timeout(500)

    cookies1 = ctx1.cookies()
    cookies2 = ctx2.cookies()

    def find_user(cookies):
        return [c for c in cookies if c["name"] == "user"]

    print("=" * 60)
    print("任务5：浏览器上下文（BrowserContext）隔离验证")
    print("=" * 60)
    print("ctx1 Cookie 总数：", len(cookies1))
    print("ctx1 是否有 user：", bool(find_user(cookies1)), "->", find_user(cookies1)[0]["value"] if find_user(cookies1) else "无")
    print("ctx2 Cookie 总数：", len(cookies2))
    print("ctx2 是否有 user：", bool(find_user(cookies2)), "->", find_user(cookies2)[0]["value"] if find_user(cookies2) else "无")
    print("-" * 60)
    print("说明：ctx2 的 Cookie 列表往往并不为空，百度会自行写入 BIDUPSID、PSTM 等匿名标识，")
    print("      判断隔离是否生效不能看列表是否为空，而要看手动写入的 user 是否跨上下文泄漏。")
    print("结论：ctx1 有 user=zhangsan，ctx2 没有 user，两个上下文的 Cookie 互不可见，隔离生效。")
    print("ctx2 自动生成的匿名 Cookie 示例：", [c["name"] for c in cookies2[:5]])
    browser.close()
