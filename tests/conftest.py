"""pytest 共享夹具（fixtures）。

conftest.py 是 pytest 的约定文件名：放在 tests/ 目录下，
里面的 fixture 会自动对该目录下所有测试文件可用，不需要 import。

这个文件今天只放一个 fixture：把"解析样本日志"这件重复的事做成一次准备。
"""

import pytest

from tools.log_parse import SAMPLE, parse_log


@pytest.fixture
def records():
    """解析样本日志，返回 25 条记录。

    用法：测试函数把 `records` 写成参数名，pytest 会自动注入返回值：
        def test_xxx(records):
            assert len(records) == 25

    注意两件事：
    1. 用例函数里不要再写 `parse_log(SAMPLE)`，直接用 `records`。
    2. 默认作用域是 function：每条用例各拿一份新的，互不污染。
       如果想全局只算一次，写 @pytest.fixture(scope="session")，今天先不用。
    """
    recs, _ = parse_log(SAMPLE)
    return recs
