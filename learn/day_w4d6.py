"""默写热身：parse_log（12.19 周六，第 4 周收尾重默）。

第 1 周你默过一次，错在 `return records += append.records[...]` 那一行。
这次不要求写正则（LOG_RE 已 import），只写函数体。

题面：
    把整段文本解析成 (records, dirty)：
        records：list[dict]，每个 dict 有 date/time/level/module/msg 五个键
        dirty：int，脏行条数

    四步：
        1. text.splitlines() 逐行
        2. line.strip()，空的跳过（continue）
        3. LOG_RE.search(line)，None 就是脏行，dirty + 1
        4. 否则 m.groupdict() 直接得到一个五键字典，append 进 records

要求：
    1. 先初始化 dirty 和 records 两个变量，再进循环。
    2. 循环里**两种 continue**：空行一次、脏行一次。
    3. 最后一行一次 return 返回两个值（别写成先 return 再拼）。

自测（已写好，别改）：
    sample.log → 25 条有效记录、1 条脏行、第一条 level 是 INFO
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

from tools.log_parse import LOG_RE, read_text  # noqa: E402


def parse_log(text):
    dirty = 0
    records = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m = LOG_RE.search(line)
        if m is None:
            dirty +=1
            continue
        records.append(m.groupdict())
    return records,dirty
    # return dirty,records



if __name__ == "__main__":
    records, dirty = parse_log(read_text(str(ROOT / "tools" / "sample.log")))
    print("records：", len(records))
    print("dirty：", dirty)
    print("第一条：", records[0])

    assert len(records) == 25, f"记录数应为 25，实际 {len(records)}"
    assert dirty == 1, f"脏行应为 1，实际 {dirty}"
    assert records[0]["level"] == "INFO", f"第一条级别应为 INFO，实际 {records[0]['level']}"
    assert set(records[0]) == {"date", "time", "level", "module", "msg"}, f"字段不对：{set(records[0])}"
    print("\n四条断言都过。")
