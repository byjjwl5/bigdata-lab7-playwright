# 实验7 Playwright 实践（一）—— 基础操作

大数据采集与处理 · 实验7 —— Playwright 环境搭建、浏览器基础操作与动态页面采集。

## 实验内容与结果

| 任务 | 内容 | 关键 API | 运行结果 |
|---|---|---|---|
| 任务1 | Playwright 安装与配置 | `pip install playwright`、`playwright install chromium` | playwright 1.66.1，Chromium 161.0.8219.4，内核位于 `D:/ms-playwright` |
| 任务2 | 启动浏览器并访问页面 | `sync_playwright()`、`chromium.launch()`、`page.goto()` | 标题「百度一下，你就知道」，URL `https://www.baidu.com/` |
| 任务3 | 无头模式与有头模式对比 | `chromium.launch(headless=True/False)` | 无头启动约 1.15s，有头约 1.49s，API 行为一致 |
| 任务4 | 页面截图与信息获取 | `page.screenshot(full_page=True)`、`locator.screenshot()`、`count()` | 生成 `baidu_full.png`、`baidu_btn.png`，源码长度 715837 字符 |
| 任务5 | 浏览器上下文隔离 | `browser.new_context()`、`context.cookies()` | ctx1 有 `user=zhangsan`，ctx2 无该 Cookie，隔离生效 |
| 任务6 | 爬取 2020—2026 软科中国大学排名 | `wait_for_selector()`、`wait_for_function()`、`page.evaluate()` | 7 个年度每年前 10 名共 70 条；2026 主榜 30 条，落成 CSV |

## 运行方式

```bash
# 1. 安装依赖与 Chromium 内核（国内可指定镜像源）
python -m pip install playwright
set PLAYWRIGHT_BROWSERS_PATH=D:/ms-playwright
set PLAYWRIGHT_DOWNLOAD_HOST=https://npmmirror.com/mirrors/playwright/
python -m playwright install chromium

# 2. 依次运行 6 个任务脚本（项目根目录）
python task1_install.py
python task2_launch.py
python task3_headless_compare.py
python task4_screenshot.py
python task5_context_isolation.py
python task6_shanghairanking.py
```

说明：脚本通过 `pw_util.py` 统一设置内核目录，并在环境存在 `HTTPS_PROXY` 时让浏览器走同一代理、`goto` 带重试，保证网络抖动时仍可稳定运行。各脚本运行输出已保存到 `data/task*_output.txt`。

## 文件说明

- `task1_install.py`：环境与内核验证
- `task2_launch.py`：启动浏览器访问百度
- `task3_headless_compare.py`：无头/有头模式对比
- `task4_screenshot.py`：整页截图、元素截图、页面信息
- `task5_context_isolation.py`：两个 BrowserContext 的 Cookie 隔离验证
- `task6_shanghairanking.py`：2020—2026 软科中国大学排名采集
- `pw_util.py`：公共辅助（内核目录、代理、带重试的 goto）
- `gen_screenshots.py`：把真实代码与运行输出渲染为报告截图
- `data/`：各任务运行输出、软科排名 CSV
- `screenshots/`：6 张报告截图与百度整页/按钮截图
- `大数据采集与处理实验报告-7-已完成.docx`：填写完成的实验报告
- `作业提交说明.txt`：提交说明

## 环境

Python 3.13.14 + playwright 1.66.1 + Chromium 161.0.8219.4，Windows 11。
