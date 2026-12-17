"""默写热身：写一条测试用例（第 4 周第 4 天，12.17 早）。

这一天的默写换了对象——不默写被测函数，默写"测试函数"。
这是面试里更常被要求的东西：给你一个行为，现场写一条用例。

题面：
    被测对象：tools.log_cli.main(argv)，它 print 报告，不返回值。
    要测的行为：传 --top 5 时，报告的"模块消息"部分应该正好 5 条。

要求：
    1. 用 pytest 内置 fixture capsys 截获输出。
    2. 断言输出里有 "前 5 条"（报告标题会写这个）。
    3. 断言消息行恰好 5 条 —— 用 out.count(" | ") == 5。
    4. 断言失败时给出可读的说明（带实际数量）。

怎么算通过：
    用下面这条命令跑，应该 1 passed：
        python -m pytest learn/day_w4d4.py -v

    想验证失败说明写得好不好：把断言里的 5 偷偷改成 6，再跑一次，
    看报错是不是一眼能看懂"实际几条"。看完记得改回来。
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))

from tools.log_cli import main  # noqa: E402


def test_top_five(capsys):
    main(["tools/sample.log","--top","5"])
    out = capsys.readouterr().out
    assert "前 5 条" in out
    message_count = out.count(" | ")
    assert message_count == 5,f"模块消息应为 5 条，实际 {message_count} 条"

