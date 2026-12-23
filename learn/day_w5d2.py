"""第 5 周第 2 天：默写 report()

题目：不看 tools/log_cli.py，写出 report(path, top=10, level=None, module=None)
的完整实现，让下面三种调用的输出与线上工具一个字都不差。

    report("tools/sample.log")
    report("tools/sample.log", top=3)
    report("tools/sample.log", level="ERROR")

输出长这样（三种调用里的第一种）：

    总行数: 26, 有效: 25, 脏行: 1
    时间跨度: 2026-11-24 08:00:01 ~ 2026-11-24 08:20:05
    级别统计: INFO=15 WARN=4 ERROR=4 DEBUG=2
    模块消息（前 10 条）:
      system | boot sequence started
      ...

要求：
- 文件读不出来时，只打印一行 `文件读取失败或不存在: <path>` 就返回
- --level 过滤时，要多打印一行 `级别过滤: ERROR`，位置在"级别统计"之后、"模块消息"之前
- --module 过滤时同理，打印 `模块过滤: perception`
- 消息行格式：两个空格 + 模块 + " | " + 消息
- 时间跨度按全部有效记录算，不按过滤后的算

写完后运行：
    & "C:\\Users\\LQW\\AppData\\Local\\Programs\\Python\\Python311\\python.exe" learn\\day_w5d2.py
"""
import argparse
import contextlib
import io

try:
    # 被 pytest 或其他模块导入时：从仓库根目录找 tools.log_parse
    from tools.log_parse import (
        count_levels,
        module_messages,
        parse_log,
        read_text,
        time_span,
    )
except ModuleNotFoundError:
    # 直接 python tools/log_cli.py 运行时：脚本所在目录就是 tools/
    from log_parse import (
        count_levels,
        module_messages,
        parse_log,
        read_text,
        time_span,
    )

def report(path, top=10, level=None, module=None):
    # 在这里默写，允许调用 read_text / parse_log / count_levels / time_span / module_messages
    text = read_text(path)
    if text =="":
        print(f"文件读取失败或不存在: {path}")
        return

    records,dirty = parse_log(text)
    print(f"总行数: {len(text.splitlines())}, 有效: {len(records)}, 脏行: {dirty}")

    start, end = time_span(records)
    print(f"时间跨度: {start} ~ {end}")

    counts = count_levels(records)
    print("级别统计: " + " ".join(f"{k}={v}" for k, v in counts.most_common()))

    if level is not None:
        records = [r for r in records if r["level"] == level]
        print(f"级别过滤: {level}")

    if module is not None:
        records = [r for r in records if r["module"] == module]
        print(f"模块过滤: {module}")

    pairs = module_messages(records)[:top]
    print(f"模块消息（前 {top} 条）:")
    for mod, mes in pairs:
        print(f"  {mod} | {mes}")
      

    


if __name__ == "__main__":
    print("--- 默认 ---")
    report("tools/sample.log")
    print("--- top=3 ---")
    report("tools/sample.log", top=3)
    print("--- level=ERROR ---")
    report("tools/sample.log", level="ERROR")
    print("--- 不存在的文件 ---")
    report("tools/no_such_file.log")
