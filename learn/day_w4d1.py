"""默写热身：count_levels（第 4 周第 1 天）。

题面：
    输入 records（parse_log 返回的记录列表，每条是 dict，含 level 字段）。
    输出：{级别: 条数}，只统计传入的记录，不读文件。

要求：
    1. 只能用一次 return。
    2. 不许 for 循环 + append 的写法。
    3. 在函数下面用一行注释回答：为什么用生成器表达式，而不是先建一个列表？

自测（已写好，别改，直接跑）：
    INFO=15 WARN=4 ERROR=4 DEBUG=2
"""

import sys
from collections import Counter
from pathlib import Path

# 让 learn/ 下的脚本也能 import 到仓库根目录的 tools/
ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

from tools.log_parse import parse_log, read_text  # noqa: E402


def count_levels(records):
    # TODO: 在这里写（一行）
    return Counter(r["level"] for r in records)


# 为什么用生成器表达式，而不是先建一个列表：不需要把结果整体留下来的时候，用生成器。


if __name__ == "__main__":
    # 两段式：read_text 负责"读成字符串"，parse_log 负责"把字符串解析成记录"
    text = read_text(str(ROOT / "tools" / "sample.log"))
    # parse_log 返回 (records, dirty)，逗号前那个 _ 是"脏行数，这里不用"
    records, _ = parse_log(text)
    result = count_levels(records)

    print(f"INFO={result['INFO']} WARN={result['WARN']} "
          f"ERROR={result['ERROR']} DEBUG={result['DEBUG']}")
    print(f"dict(result) = {dict(result)}")
    print(f"type = {type(result).__name__}")
