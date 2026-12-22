# 用例清单（测试用例表）

> 用途：把 `tests/` 下散落的测试函数整理成"可交付、可评审"的用例清单。
> **核心规则：每条用例必须能指回一条需求；每条用例必须指向一个真实存在的测试。**
> 两者有一边空着，就说明要么漏测，要么写了白测。

## 一、需求清单

| 需求 ID | 需求内容 | 可判定点 |
|---|---|---|
| REQ-01 | 读取日志文件全文：先 UTF-8，失败转 GBK，两次都失败返回空串；文件不存在返回空串 | 返回值内容 / 是否为 `""` |
| REQ-02 | 按正则解析每行五个字段（date/time/level/module/msg）；不合法行跳过并计数，不影响其他行 | records 条数 / dirty 计数 / 字段值 |
| REQ-03 | 按 level 统计条数，只统计传入的有效记录 | 各级别条数与期望值一致 |
| REQ-04 | 计算首末记录的时间跨度，格式 `YYYY-MM-DD HH:MM:SS`；无记录返回 `("","")` | 元组两个字符串值 |
| REQ-05 | 按 module 统计消息条数 | 各模块条数与期望值一致 |
| REQ-06 | 命令行支持 `path`、`--top N`、`--level` 三个参数 | 输出内容与参数筛选结果 |
| REQ-07 | 命令行新增 `--module NAME`：在消息列表上只保留该模块的记录（与 `--level` 同一位置过滤，不改变总行数 / 时间跨度 / 级别统计这三项文件级统计）；同时打印一行 `模块过滤: NAME`。不传时输出与改动前完全一致（向后兼容）。模块名不存在或为空串时输出 0 条消息、正常退出、不报错 | 消息行数 / 是否出现指定模块以外的模块 / 不传时的输出 / 非法模块名是否报错 |
| REQ-07 | 命令行新增 `--module NAME`先按模块过滤记录，再做统计与打印，不传时行为完全不变，非法 / 不存在的模块名输出 0 条、正常退出、不报错 | 是否为指定模块记录/不传时输出内容/非法或不存在模块名时输出内容 |

## 二、用例清单

| 用例ID | 需求ID | 用例名 | 前置条件 | 输入 | 预期结果 | 优先级 | 标记 | 对应测试 |
|---|---|---|---|---|---|---|---|---|
| TC-01 | REQ-01 | 文件不存在返回空串 | 路径指向不存在的文件 | `tools/no_such_file.log` | 返回 `""`，不抛异常 | P1 | - | `test_log_parse.py::test_read_missing_file` |
| TC-02 | REQ-01 | UTF-8 文件可读 | `sample.log` 存在且为 UTF-8 | `tools/sample.log` | 内容包含 `lane detection timeout` | P0 | smoke | `test_log_parse.py::test_read_utf8` |
| TC-03 | REQ-01 | GBK 文件可读（编码回退生效） | `sample_gbk.log` 为 GBK 编码 | `tools/sample_gbk.log` | 内容包含 `系统自检完成` | P0 | - | `test_log_parse.py::test_read_gbk` |
| TC-04 | REQ-02 | 样本解析：25 有效 + 1 脏行 | 样本共 26 行，含 1 行不可解析 | `SAMPLE` | `len(records)==25`、`dirty==1`、首条 level=INFO / module=system | P0 | smoke | `test_log_parse.py::test_parse_counts` |
| TC-05 | REQ-02 | 空文本解析（边界） | 无 | `""` | `records==[]`、`dirty==0` | P1 | - | `test_log_parse.py::test_parse_empty` |
| TC-06 | REQ-03 | 四级分布统计 | 25 条有效记录 | `records` | `{INFO:15, WARN:4, ERROR:4, DEBUG:2}` | P0 | - | `test_log_parse.py::test_count_levels` |
| TC-07 | REQ-03 | 按 ERROR 过滤计数 | 同上 | `level="ERROR"` | 4 条 | P1 | smoke+data | `test_parametrize.py::test_filter_by_level[ERROR-4]` |
| TC-08 | REQ-03 | 按 WARN 过滤计数 | 同上 | `level="WARN"` | 4 条 | P1 | smoke+data | `test_parametrize.py::test_filter_by_level[WARN-4]` |
| TC-09 | REQ-03 | 按 INFO 过滤计数 | 同上 | `level="INFO"` | 15 条 | P1 | smoke+data | `test_parametrize.py::test_filter_by_level[INFO-15]` |
| TC-10 | REQ-03 | 按 DEBUG 过滤计数 | 同上 | `level="DEBUG"` | 2 条 | P1 | smoke+data | `test_parametrize.py::test_filter_by_level[DEBUG-2]` |
| TC-11 | REQ-03 | INFO 为占比最高的级别 | 同上 | `count_levels(records)` | INFO 条数大于 WARN / ERROR / DEBUG | P2 | - | `test_practice.py::test_info_is_most` |
| TC-12 | REQ-03 | 级别计数 INFO（内联参数） | 同上 | `("INFO", 15)` | 15 | P2 | data | `test_practice.py::test_level_count[INFO-15]` |
| TC-13 | REQ-03 | 级别计数 WARN（内联参数） | 同上 | `("WARN", 4)` | 4 | P2 | data | `test_practice.py::test_level_count[WARN-4]` |
| TC-14 | REQ-03 | 级别计数 ERROR（内联参数） | 同上 | `("ERROR", 4)` | 4 | P2 | data | `test_practice.py::test_level_count[ERROR-4]` |
| TC-15 | REQ-03 | 级别计数 DEBUG（内联参数） | 同上 | `("DEBUG", 2)` | 2 | P2 | data | `test_practice.py::test_level_count[DEBUG-2]` |
| TC-16 | REQ-04 | 时间跨度首末值 | 25 条有效记录 | `records` | `("2026-11-24 08:00:01", "2026-11-24 08:20:05")` | P1 | - | `test_log_parse.py::test_time_span` |
| TC-17 | REQ-05 | 模块消息列表 25 项 | 同上 | `records` | 长度 25；第 1 项 `("system","boot sequence started")`；第 12 项 `("perception","lane detection timeout")` | P1 | - | `test_log_parse.py::test_module_messages` |
| TC-18 | REQ-05 | 模块计数 perception | 同上 | `module="perception"` | 6 条 | P1 | data | `test_parametrize.py::test_module_message_count[perception-6]` |
| TC-19 | REQ-05 | 模块计数 system | 同上 | `module="system"` | 5 条 | P1 | data | `test_parametrize.py::test_module_message_count[system-5]` |
| TC-20 | REQ-05 | 模块计数 can | 同上 | `module="can"` | 5 条 | P1 | data | `test_parametrize.py::test_module_message_count[can-5]` |
| TC-21 | REQ-05 | 模块计数 planner | 同上 | `module="planner"` | 4 条 | P1 | data | `test_parametrize.py::test_module_message_count[planner-4]` |
| TC-22 | REQ-05 | 模块计数 control | 同上 | `module="control"` | 3 条 | P1 | data | `test_parametrize.py::test_module_message_count[control-3]` |
| TC-23 | REQ-05 | 模块计数 camera | 同上 | `module="camera"` | 2 条 | P1 | data | `test_parametrize.py::test_module_message_count[camera-2]` |
| TC-24 | REQ-06 | 默认参数输出全量报告 | 用 `tools/sample.log` | `["tools/sample.log"]` | 含总行数 26 / 有效 25 / 脏行 1 / 时间跨度 / 四级统计 | P0 | - | `test_log_cli.py::test_default_output` |
| TC-25 | REQ-06 | `--level ERROR` 只输出该级别 | 同上 | `["tools/sample.log","--level","ERROR"]` | 含 `级别过滤: ERROR`；消息行 = 4 条 | P0 | - | `test_log_cli.py::test_level_filter` |
| TC-26 | REQ-06 | `--top 3` 限制输出条数 | 同上 | `["tools/sample.log","--top","3"]` | 含 `前 3 条`；消息行 ≤ 3 | P1 | - | `test_log_cli.py::test_top_limit` |
| TC-27 | REQ-06 | 文件不存在给提示不崩 | 路径不存在 | `["tools/no_such_file.log"]` | 含 `文件读取失败或不存在`；**不含** `总行数` | P1 | - | `test_log_cli.py::test_missing_file` |
| TC-28 | REQ-01 | 两种编码都解不开返回空串 | 造一个非法字节文件 | `b"\xff\xfe\xfd\xff"` | 返回 `""`，不抛异常 | P1 | - | `test_log_parse.py::test_read_both_encoding_fail` |
| TC-29 | REQ-02 | 空行被跳过且不计脏行 | 样本每行后插一个空行 | `SAMPLE.replace("\n","\n\n")` | `len(records)==25`、`dirty==1` | P1 | - | `test_log_parse.py::test_parse_skip_blank_lines` |
| TC-30 | REQ-04 | 空记录列表 | 无 | `[]` | 返回 `("", "")` | P1 | - | `test_log_parse.py::test_time_span_empty` |
| TC-31 | REQ-07 | `--module perception` 只留该模块消息 | 用 `tools/sample.log`（perception 共 6 条） | `["tools/sample.log","--module","perception"]` | 含 `模块过滤: perception`；消息行 6 条；**不含** `system \| boot sequence started`；级别统计仍为 `INFO=15 WARN=4 ERROR=4 DEBUG=2`（过滤不改变文件级统计） | P1 | - | `test_log_cli.py::test_module_filter` |
| TC-32 | REQ-07 | 不传 `--module` 行为与改动前一致 | 同上 | `["tools/sample.log"]` | 与 TC-24 完全一致：含总行数 26 / 有效 25 / 脏行 1 / 时间跨度 / 四级统计；**不含** `模块过滤:`（证明没多做） | P0 | - | `test_log_cli.py::test_module_default_unchanged` |
| TC-33 | REQ-07 | 不存在的模块名输出 0 条不报错 | 同上 | `["tools/sample.log","--module","nosuchmodule"]` | 含 `模块过滤: nosuchmodule`；**没有任何消息行**（断言输出中分隔符出现 0 次）；不抛异常、退出码 0 | P1 | - | `test_log_cli.py::test_module_unknown` |
| TC-31 | REQ-07 | 按模块过滤只留该模块消息 | `sample.log` 存在（25 条有效记录） | ["tools/sample.log", "--module", "perception"]| 输出中 perception 消息 6 条；不出现`[system]` 字样 | P1 | - | `test_log_cli.py::test_module_filter` |
| TC-32 | REQ-07 | 空模块名 | 无 | `[]` | 返回 `("", "")` | P2 | - | `test_log_parse.py::test_time_span_empty` |
| TC-33 | REQ-07 | 非法模块名 | 无 | `[]` | 返回 `("", "")` | P2 | - | `test_log_parse.py::test_time_span_empty` |

## 三、覆盖与缺口

**用例总数 33 条，与 `pytest` 收集到的 33 条一致。**

| 需求 | 用例数 | 状态 |
|---|---|---|
| REQ-01 读文件（含编码回退、文件不存在、双编码失败） | 4 | 已覆盖 |
| REQ-02 解析（含脏行、空文本、空行跳过） | 3 | 已覆盖 |
| REQ-03 级别统计 | 10 | 已覆盖 |
| REQ-04 时间跨度（含空列表） | 2 | 已覆盖 |
| REQ-05 模块统计 | 7 | 已覆盖 |
| REQ-06 命令行接口 | 4 | 已覆盖（12.15 补齐） |

### 代码覆盖率（12.22 加 `--module` 后）

```
tools\log_cli.py        67     28    58%   31-33, 131-134, 139-163, 167-172
tools\log_parse.py      65     22    66%   158-193, 197
TOTAL                  132     50    62%
```

33 条用例全绿。`log_cli.py` 从 63 行涨到 67 行（新增参数与过滤），未覆盖行仍是自测区 `_run/_check`、`__main__` 入口和 `except ModuleNotFoundError` 的备选 import 分支。

### REQ-07 的实现记录（12.22）

`--module` 是第一个**先写需求、再写用例、最后写实现**的参数，走完了完整链路：

1. 需求里钉死了两件容易含糊的事：过滤只作用于消息列表（不改总行数/时间跨度/级别统计）、空串与不存在的模块名都输出 0 条且不报错
2. 三条用例先写，跑出 `SystemExit: 2 / unrecognized arguments` 的红线
3. 实现后 33 条全绿；其中 TC-32（向后兼容）在实现前后都必须绿——它的价值不是"改完变绿"，而是"改完不许变红"
4. 踩到一个坑：`if module:` 会把 `--module ""` 当成没传参，必须写 `if module is not None`

### 代码覆盖率（12.17 补测后）

```
tools\log_parse.py      65     22    66%   158-193, 197
tools\log_cli.py        63     28    56%   31-33, 122-125, 130-154, 158-163
TOTAL                  128     50    61%
```

**剩余未覆盖行全部是"不该被 pytest 覆盖"的代码**：两个文件的自测区 `_run()` / `_check()`、`__main__` 入口、以及 `log_cli` 里 `except ModuleNotFoundError` 的备选 import 分支。业务逻辑本身已无未覆盖分支。

补 TC-28~30 之前覆盖率 58%，补之后 61%；`log_parse.py` 从 60% 升到 66%，剩余 36 行全是自测区。


### REQ-06 的补齐记录

12.14 建表时发现：`tools/log_cli.py` 的 `build_parser` / `report` / `main` **一条自动化用例都没有**，功能已交付、已写进 README，但没有任何回归保护。这是清单表发现的第一个真实漏洞。

12.15 补齐 TC-24 ~ TC-27，写进 `tests/test_log_cli.py`。补齐过程中遇到并解决了两个技术点：

1. **导入路径不兼容**：`log_cli.py` 写的是 `from log_parse import ...`，只在 `python tools/log_cli.py` 时有效；pytest 从仓库根跑会 `ModuleNotFoundError`。改为 `try: from tools.log_parse ... / except ModuleNotFoundError: from log_parse ...`，两种方式都通。
2. **函数无返回值怎么测**：`main()` 只 `print` 不 `return`，用 pytest 内置 fixture `capsys` 截获标准输出——`capsys.readouterr().out` 得到输出字符串再断言。

## 四、优先级规则

- **P0**：坏了整个工具不可用，或核心结论失效（读不出文件、解析全挂、统计全错）
- **P1**：单个场景错，但工具整体还能用（某个级别数错、时间跨度错）
- **P2**：辅助性断言，错了不影响主结论（"INFO 最多"这种相对关系）

**现有 P0 共 7 条**（TC-02、TC-03、TC-04、TC-06、TC-24、TC-25、TC-32）。
P0 全塞满等于没有优先级，所以这个规模是合适的。
