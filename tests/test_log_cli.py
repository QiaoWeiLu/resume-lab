"""第 4 周第 2 天：把 tools/log_cli.py 自测区改写成 pytest 用例（TC-24 ~ TC-27）。

被测对象是 main(argv)，它直接 print 不返回值，
所以用 pytest 内置的 capsys 抓输出再断言。

跑法（务必在 D:\\resume-lab 下）：
    python -m pytest tests/test_log_cli.py -v
"""

import pytest

from tools.log_cli import main


# ---------------------------------------------------------------- TC-24 已给
def test_default_output(capsys):
    """TC-24 / REQ-06：默认参数输出全量报告。"""
    main(["tools/sample.log"])
    out = capsys.readouterr().out

    assert "总行数: 26" in out
    assert "有效: 25" in out and "脏行: 1" in out
    assert "时间跨度: 2026-11-24 08:00:01 ~ 2026-11-24 08:20:05" in out
    assert "INFO=15" in out and "WARN=4" in out
    assert "ERROR=4" in out and "DEBUG=2" in out


# ---------------------------------------------------------------- TC-25 待填
def test_level_filter(capsys):
    """TC-25 / REQ-06：--level ERROR 只输出该级别。

    要求：
        1. main(["tools/sample.log", "--level", "ERROR"])
        2. 输出里有 "级别过滤: ERROR"
        3. 消息行只剩 4 条 —— 用 out.count(" | ") == 4
           （" | " 是消息行的分隔符，数它就知道有几条消息）
        4. 输出里不应出现其他级别的消息
    """
    main(["tools/sample.log", "--level", "ERROR"])
    out = capsys.readouterr().out

    assert "级别过滤: ERROR" in out
    assert out.count(" | ") == 4


# ---------------------------------------------------------------- TC-26 待填
def test_top_limit(capsys):
    """TC-26 / REQ-06：--top 3 限制输出条数。

    要求：
        1. main(["tools/sample.log", "--top", "3"])
        2. 输出里有 "前 3 条"
        3. 消息行不超过 3 条 —— out.count(" | ") <= 3
    """
    main(["tools/sample.log", "--top", "3"])
    out = capsys.readouterr().out

    assert "前 3 条" in out
    assert out.count(" | ") <= 3


# ---------------------------------------------------------------- TC-27 待填
def test_missing_file(capsys):
    """TC-27 / REQ-06：传入不存在的文件，给提示、不抛异常。

    要求：
        1. main(["tools/no_such_file.log"])
        2. 输出里有 "文件读取失败或不存在"
        3. 不要把整个报告打出来 —— 断言 out 里没有 "总行数"

    难点提示：这条用例如果 main 抛了异常，用例本身就是失败（Error），
    所以你不需要额外断言"没抛异常"，只要它能跑到断言那行，就说明没抛。
    """
    main(["tools/no_such_file.log"])
    out = capsys.readouterr().out

    assert "文件读取失败或不存在" in out
    assert "总行数" not in out


def test_module_filter(capsys):
    
    main(["tools/sample.log", "--module", "perception"])
    out = capsys.readouterr().out

    assert out.count("perception | ") == 6
    assert "system | boot sequence started" not in out
    assert "INFO=15" in out

def test_module_default_unchanged(capsys):
    
    main(["tools/sample.log"])
    out = capsys.readouterr().out

    assert "模块过滤:" not in out
    assert "有效: 25" in out
    assert "级别统计: INFO=15" in out

def test_module_unknown(capsys):
    
    main(["tools/sample.log", "--module", "nosuchmodule"])
    out = capsys.readouterr().out

    assert out.count(" | ") == 0
    assert "模块过滤: nosuchmodule" in out