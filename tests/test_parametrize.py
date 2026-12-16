"""Day9（第 2 周第 2 天）：fixture 与 parametrize。

两个任务：
  A. fixture 已写在 tests/conftest.py，你的工作是把 test_log_parse.py 里
     4 条重复调用 parse_log(SAMPLE) 的用例改成用 `records` 参数注入。
  B. 本文件用 parametrize 把"同一逻辑、不同输入"批量跑：一条函数当 N 条用例。

跑法：python -m pytest tests -v
"""
import json
from pathlib import Path

import pytest

from tools.log_parse import count_levels, module_messages


DATA_DIR = Path(__file__).parent / "data"

def _load(name):
    """按场景名读数据文件，返回整个字典。"""
    path = DATA_DIR / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8"))

LEVEL_CASES = _load("level_cases")["cases"]
MODULE_CASES = _load("module_cases")["cases"]

# ---------------------------------------------------------------- A：按级别过滤
@pytest.mark.smoke
@pytest.mark.data
@pytest.mark.parametrize("level, expected", LEVEL_CASES)
def test_filter_by_level(records, level, expected):
    """按级别过滤后，条数应该等于 expected。

    parametrize 的含义：这个函数会跑 4 次，每次把 (level, expected) 依次填进去。
    报告里会显示 test_filter_by_level[ERROR-4] 这样的 4 条独立用例。
    """
    filtered = [r for r in records if r["level"] == level]
    assert len(filtered) == expected


# ---------------------------------------------------------------- B：按模块统计
@pytest.mark.data
@pytest.mark.parametrize("module, expected", MODULE_CASES)
def test_module_message_count(records, module, expected):
    """每个模块产出的消息条数应等于 expected。

    要求：用 module_messages(records) 拿到 (module, msg) 列表，
    再数其中 module 等于参数的那个有多少条。
    提示：列表推导 + if 过滤，再 len()。也可以直接数 records 里 module 匹配的条数。
    """
    count = len([r for r in records if r['module'] == module])
    assert count == expected, f"模块 {module} 实际 {count} 条，期望 {expected} 条"
