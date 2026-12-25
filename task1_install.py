# -*- coding: utf-8 -*-
"""任务1：Playwright 安装与配置验证
依次检查 Python 版本、playwright 包版本、Chromium 内核路径，并启动一次浏览器确认可用。
"""
import os
import sys
import platform
import importlib.metadata

# 内核目录（与安装时设置的 PLAYWRIGHT_BROWSERS_PATH 保持一致）
os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", r"D:/ms-playwright")

print("=" * 56)
print("任务1：Playwright 安装与配置验证")
print("=" * 56)

# 1. Python 版本
print("Python 版本 :", platform.python_version(), f"({sys.executable})")

# 2. playwright 包版本
ver = importlib.metadata.version("playwright")
print("playwright 版本 :", ver)

# 3. 内核目录
print("浏览器内核目录 :", os.environ["PLAYWRIGHT_BROWSERS_PATH"])
for name in sorted(os.listdir(os.environ["PLAYWRIGHT_BROWSERS_PATH"])):
    print("   -", os.path.join(os.environ["PLAYWRIGHT_BROWSERS_PATH"], name))

# 4. 用 sync_playwright 实际启动一次 Chromium，确认内核可执行文件存在且能启动
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    exe = p.chromium.executable_path
    print("Chromium 可执行文件 :", exe)
    print("可执行文件存在 :", os.path.exists(exe))
    browser = p.chromium.launch(headless=True)
    print("Chromium 版本 :", browser.version)
    browser.close()

print("验证结论：Playwright 安装成功，Chromium 内核可用。")
