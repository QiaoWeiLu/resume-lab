"""默写热身：级别统计那一行（第 4 周第 5 天，12.18 早）。

题面：
    写一个函数，输入 records（parse_log 返回的记录列表），返回这样一行字符串：

        级别统计: INFO=15 WARN=4 ERROR=4 DEBUG=2

    规则：
        1. 前面固定是 "级别统计: "
        2. 后面每一项是 "级别=条数"，项与项之间用**一个空格**连接
        3. 顺序按**次数从多到少**排（次数相同按首次出现顺序）

要求：
    1. 用 count_levels(records) 拿计数结果，不要自己再数一遍。
    2. 排序用 Counter 自带的方法，不要手写 sorted(...)。
    3. 整行用一次 return 拼出来，不许 for 循环 + 字符串加号。

自测（已写好，别改）：
    正常：级别统计: INFO=15 WARN=4 ERROR=4 DEBUG=2
    空表：级别统计:
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

from tools.log_parse import count_levels, parse_log, read_text  # noqa: E402


def levels_line(records):
    count = count_levels(records)
    count_levels_line = ("级别统计: " + " ".join(f"{k}={v}" for k,v in count.most_common()))
    return count_levels_line


if __name__ == "__main__":
    text = read_text(str(ROOT / "tools" / "sample.log"))
    records, _ = parse_log(text)

    print("正常：", levels_line(records))
    print("空表：", repr(levels_line([])))      # 空表返回什么不做要求，看一眼即可

    assert levels_line(records) == "级别统计: INFO=15 WARN=4 ERROR=4 DEBUG=2"
    print("\n断言通过。")
