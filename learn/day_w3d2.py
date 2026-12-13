"""第 3 周第 2 天默写卷（2026.12.09）。

规则：
- 只看每个函数上方的“要求”，不许打开 tools/log_parse.py。
- 把两个 raise NotImplementedError 换成真正的实现。
- 填完保存，运行：python learn\\day_w3d2.py
- 打印出 OK 才算过；报什么错自己先读一遍再改。

已经给出的（不算默写内容）：导入语句、LOG_RE 正则、末尾自检。
"""
from collections import Counter
from pathlib import Path
import re

LOG_RE = re.compile(
    r"""
    (?P<date>\d{4}-\d{2}-\d{2})\s+
    (?P<time>\d{2}:\d{2}:\d{2})\s+
    (?P<level>\w+)\s+
    \[(?P<module>\w+)\]\s+
    (?P<msg>.+)
    """,
    re.VERBOSE,
)


# ---------------------------------------------------------------- 题 1
def parse_log(text):
    """把整段文本解析成 (records, dirty)。

    records：list[dict]，每个 dict 有 date/time/level/module/msg 五个键
    dirty：int，脏行条数（空行不算脏行）

    步骤：
        1. text.splitlines() 逐行
        2. line.strip()；不是 line 就 continue（空行直接跳过，不计数）
        3. m = LOG_RE.search(line)；m 是 None 就是脏行，dirty += 1
        4. 否则 m.groupdict() 直接得到五键字典，append 进 records

    要求：
        - dirty += 1 之后必须 continue，否则下一步会对 None 调方法
        - return 在循环外，返回元组 (records, dirty)
    """
    dirty = 0
    records = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m = LOG_RE.search(line)
        if m is None:
            dirty += 1
            continue
        records.append(m.groupdict())
    return records, dirty


# ---------------------------------------------------------------- 题 2
def count_levels(records):
    """统计每个 level 出现的次数，返回 Counter。

    约束：不许写 for 循环累加，用 Counter 一步到位。
    提示：Counter 的参数是可以逐个产出值的迭代对象。
    """
    return Counter(r["level"] for r in records)


# ---------------------------------------------------------------- 自检（不用改）
def _check():
    sample = Path(__file__).parent.parent / "tools" / "sample.log"
    text = sample.read_text(encoding="utf-8")
    assert len(text.splitlines()) == 26, "样本文件应该是 26 行"

    records, dirty = parse_log(text)
    assert dirty == 1, f"脏行应为 1，实际 {dirty}"
    assert len(records) == 25, f"有效记录应为 25，实际 {len(records)}"
    assert set(records[0]) == {"date", "time", "level", "module", "msg"}, \
        f"字典键不对：{sorted(records[0])}"
    assert records[0]["level"] == "INFO", "第一条的 level 应是 INFO"
    assert records[0]["module"] == "system", "第一条的 module 应是 system"
    assert records[-1]["time"] == "08:20:05", "最后一条时间应是 08:20:05"

    c = count_levels(records)
    assert c["INFO"] == 15, f"INFO 应为 15，实际 {c['INFO']}"
    assert c["WARN"] == 4, f"WARN 应为 4，实际 {c['WARN']}"
    assert c["ERROR"] == 4, f"ERROR 应为 4，实际 {c['ERROR']}"
    assert c["DEBUG"] == 2, f"DEBUG 应为 2，实际 {c['DEBUG']}"

    print("OK：两道全对")


if __name__ == "__main__":
    _check()