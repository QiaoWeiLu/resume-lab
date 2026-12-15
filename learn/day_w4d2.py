"""默写热身：time_span（第 4 周第 2 天，12.15 早）。

题面：
    输入 records（parse_log 返回的记录列表，每条有 date 和 time 两个键，都是字符串）。
    输出：(最早时刻, 最晚时刻)，格式 "YYYY-MM-DD HH:MM:SS"。
    没有记录时返回 ("", "")。

提示（题面自带，这次给你）：
    日期时间写成 "YYYY-MM-DD HH:MM:SS" 这种格式时，字符串比大小就等于时间比大小
    （高位在左边）。所以不用转 datetime。

要求：
    1. 先处理空列表，直接返回 ("", "")。
    2. 把每条记录的 date 和 time 拼起来，取 min 和 max。
    3. 不许 import datetime。

自测（已写好，别改）：
    最早 2026-11-24 08:00:01，最晚 2026-11-24 08:20:05，空列表返回 ('', '')
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

from tools.log_parse import parse_log, read_text  # noqa: E402


def time_span(records):
    if not records:
        return ("", "")
    dateandtime = [f"{i['date']} {i['time']}" for i in records]
    return min(dateandtime), max(dateandtime)



if __name__ == "__main__":
    text = read_text(str(ROOT / "tools" / "sample.log"))
    records, _ = parse_log(text)

    print("正常：", time_span(records))
    print("空表：", time_span([]))
