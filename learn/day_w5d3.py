"""第 5 周第 3 天默写卷（2026.12.24）：给一个函数写两条用例。

已经给出的（不算默写内容）：导入语句、运行命令。
要你写的：下面两个 test_ 函数。

被测函数（在 tools/log_parse.py 里，可以去看它的实现）：

    def module_messages(records):
        '''返回 list[tuple[str, str]]，每项是 (module, msg)，顺序与 records 一致。'''

要求：

1. test_module_messages_normal
   自己造数据：用 read_text + parse_log 读 tools/sample.log 拿到 records
   （注意 parse_log 返回的是二元组，别接错）。
   断言：
   - 返回的条数等于 len(records)
   - 第一条的模块和消息，与 records[0] 里的值一致

2. test_module_messages_empty
   传一个空列表，断言返回空列表。
   这一条是"反向断言"，证明函数对空输入不多做任何事。

写法必须遵守本项目的规范：

    actual = module_messages(records)
    expected = ...
    assert actual == expected, f"期望 {expected}，实际 {actual}"

禁止：
- 函数里不写 assert，只 return True/False（这是假绿，12.16 踩过）
- 一条用例里写多个不相关的断言，导致失败时看不出是哪件事坏了
- 断言的提示信息里不放变量值

跑法（在仓库根目录）：

    & "C:\\Users\\LQW\\AppData\\Local\\Programs\\Python\\Python311\\python.exe" -m pytest learn/day_w5d3.py -v
"""

from tools.log_parse import module_messages, parse_log, read_text


def test_module_messages_normal():
    text = read_text("tools/sample.log")
    records, _ = parse_log(text)

    pairs = module_messages(records)          # ← 这行给你了

    # 断言一：条数对得上
    actual = len(pairs)          # 空1：pairs 有多少条？
    expected = 25       # 空2：records 有多少条？
    assert actual == expected, f"条数期望 {expected}，实际 {actual}"

    # 断言二：第一条内容对得上
    actual = pairs[0]         # 空3：pairs 的第一条是什么？
    expected = ("system", "boot sequence started")      # 空4：records[0] 里的模块和消息，怎么拼成同一个样子？
    assert actual == expected, f"首条期望 {expected}，实际 {actual}"


def test_module_messages_empty():
    actual = module_messages([])                                  # 空5：调 module_messages，传空列表 []
    expected = []                                # 空6：空输入的期望是什么
    assert actual == expected, f"期望 {expected}，实际 {actual}"