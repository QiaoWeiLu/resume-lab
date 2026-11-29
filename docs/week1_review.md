# 第 1 周复盘（2026.11.24 – 2026.11.29）

> 计划：车载方向 10 周逐日计划，第 1 周 = 语法热身 + 容器 + 日志解析 + 命令行化。
> 实际：Day1–Day4 全部完成，11.26（周三）因家中事务顺延，周六用弹性格补上 Day4，周日做复盘。

## 一、交付物与数字

| 项目 | 数据 |
|---|---|
| 提交次数 | 11 次（`32ade8d` 初始化 → `75e7b11` README） |
| Python 代码 | 4 个文件，682 行（day01 208 / day02 125 / log_parse 197 / log_cli 152） |
| 自测通过 | 4 套全绿：Day1 10/10、Day2 5/5、Day3 5/5、Day4 4/4 |
| 额外验收 | 换一份日志（`sample_other.log`）不改代码跑通 |

可展示成果：`tools/log_cli.py` —— 带 `--help` 的车载日志解析命令行工具，输出含总行数、有效/脏行、时间跨度、级别统计、模块消息列表。

## 二、本周踩过的坑（按出现次数）

| 类型 | 具体表现 | 次数 |
|---|---|---|
| `return` 位置/缺失 | 缩进到循环体内；函数算完没 return 返回 None | 2 |
| 缩进即归属 | `continue` 缩到与 `if` 同列，导致每行都跳过 | 1 |
| 括号形状混淆 | `[{...} for ...]` 造出"列表装集合"，`min()` 比不了 | 1 |
| 引号嵌套 | f-string 内层用了和外层相同的双引号 | 1 |
| 顺序不符约定 | `time_span` 返回 `(max, min)`，docstring 要 `(min, max)` | 1 |
| 概念混淆 | 把"编码异常"说成"格式不对" | 1 |

## 三、周复盘抽查五问（凭记忆答，不翻代码）

| 题 | 完成度 | 缺口 |
|---|---|---|
| 1. `dirty += 1` 后必须跟 `continue` | 半对 | 说不出不跟的报错：`AttributeError: 'NoneType' object has no attribute 'groupdict'` |
| 2. `read_text` 为什么两个 try | 半对 | 第一个 try 答对（`FileNotFoundError`），第二个说成"格式不对"（实为 `UnicodeDecodeError` 编码）；未分清"异常"与"返回 None"两类失败 |
| 3. `groupdict()` 返回什么、普通括号有何不同 | 半对 | 前半对（五键字典），后半不会：普通括号不进 `groupdict()`，只能靠 `group(3)` 数位置 |
| 4. 为什么不用转 `datetime` | 不会 | 字符串按位比 = 时间序；需记住"必须两位补零"，`'2026-1-5'` 的格式会错 |
| 5. 逻辑层与 CLI 层为什么分开 | 不会 | 逻辑层可独立测试/复用；合并后任何测试都要构造命令行参数 |

**结论：2 题完整、3 题半对。半对等于不会——换种问法就答不出。**

### 五问的标准答案（补进笔记，下次直接看这里）

1. 不跟 `continue` → 脏行走到底 → `None.groupdict()` → `AttributeError: 'NoneType' object has no attribute 'groupdict'`。见到 `'NoneType' object has no attribute XXX`，一律往回找"哪个变量是 None 却没判"。
2. 两个 `try` 各管一类错误：`open()` 抛 `FileNotFoundError`（文件不存在）、`f.read()` 抛 `UnicodeDecodeError`（内容不是 utf-8）。两者发生在不同步骤，必须嵌套。**格式不对的脏行不是异常**，`search` 返回 `None`，用 `if m is None` 处理。
3. `groupdict()` 返回 `{命名分组名: 匹配文本}`；普通括号 `(\w+)` 只进 `groups()` 元组，`groupdict()` 返回 `{}`。命名分组的价值 = 不数括号下标，加字段不用改取值代码。
4. `'YYYY-MM-DD HH:MM:SS'` 高位在左，字典序 = 时间序，直接 `min`/`max`。前提是**日期必须两位补零**，否则 `'2026-1-5'` 会被判得比 `'2026-10-1'` 晚。
5. 纯函数层给输入返回输出，可不经命令行直接 import 测试；CLI 层只负责参数、调用、打印。合并后测试必须构造 argv，且 import 会连带初始化 argparse。

## 四、英语（第 1 周目标：1 分钟自我介绍）

七句长稿 → 降级为八句短句版（见 `英文自我介绍_7句音频与原文.md` 第六节）。

当前状态（11.29 验收）：
- 第 1–4 句：能连读
- **第 5、6 句：卡住**
- 第 7、8 句：未验

第 5、6 句的问题定位与解法：
- 第 5 句 `My team tested the car's perception system / lane detection, traffic signs, AEB and parking.` —— 难点是四个并列名词要分成四次换气，不是一次说完
- 第 6 句 `I also read and maintain Python scripts / for log analysis.` —— 难点在 `maintain`（重音在第二音节）、`scripts`（/skrɪpts/ 三辅音连缀）、`Python`（PAI-thon）
- 备用简化版（面试优先保流畅）：`I tested lane detection, traffic signs, AEB and parking.` / `I can read Python scripts for log analysis.`

下周继续：第 5、6 句各练 5 分钟，再向第 7、8 句推进；周四–周五转入 15 个测试术语中英互译。

## 五、三条可复用的规则

1. **`return` 必须有，并且在循环外。** 写完函数先读 docstring 问"要返回什么"，再翻到最后看"return 了什么"。
2. **缩进就是归属。** 看缩进乱的代码，先数最底下 `return` 的列（一定是最外层），再往上推谁能管谁。
3. **括号形状决定类型。** `[]` 列表、`{}` 字典/集合、`()` 元组；反斜杠加引号嵌套永远是先查的地方。

## 六、第 2 周计划（2026.11.30 起）

主题：pytest 与持续集成。

- 把 `tools/` 里的五个函数改写成 pytest 用例（`tests/test_log_parse.py`），替换脚本内置的断言自测区
- 学会 fixture 造样本数据、`parametrize` 批量跑同一逻辑
- 生成 HTML 测试报告（`--html=`）
- 配 GitHub Actions：push 即跑 pytest，README 上挂绿灯徽章
- 目标：仓库从"能跑的脚本"变成"有测试、有 CI、有报告"的工程项目

英语：第 5–8 句过关 + 15 个测试术语（test case / defect / regression / traceability 等）。
