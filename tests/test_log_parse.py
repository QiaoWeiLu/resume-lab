"""Day8（第 2 周第 1 天）：把 tools/log_parse.py 的自测区改写成 pytest 用例。

跑法（务必在 D:\\resume-lab 下执行）：
    python -m pytest tests -v

为什么用 `python -m pytest` 而不是裸 `pytest`：
    `python -m` 会把当前目录加进 sys.path，tests/ 里才能 import tools.log_parse。

今天要填 6 条用例（第 3 条已给出，作为示范）。
每条用例只测一件事，断言用裸 `assert`，失败时 pytest 会自动显示实际值。
"""
import pytest

from tools.log_parse import (
    SAMPLE,
    count_levels,
    module_messages,
    parse_log,
    read_text,
    time_span,
)


# ---------------------------------------------------------------- 已给示范
def test_read_missing_file():
    """文件不存在 → 返回空字符串，不抛异常。"""
    assert read_text("tools/no_such_file.log") == ""


# ---------------------------------------------------------------- 待填
@pytest.mark.smoke
def test_read_utf8():
    """utf-8 文件能读出来。

    要求：读 tools/sample.log，断言结果里包含 'lane detection timeout' 这句。
    """
    text = read_text("tools/sample.log")
    assert "lane detection timeout" in text


def test_read_gbk():
    """GBK 编码的文件也能读出来（靠 read_text 里的编码回退）。

    要求：读 tools/sample_gbk.log，断言结果里包含 '系统自检完成'。
    """
    text = read_text("tools/sample_gbk.log")
    assert "系统自检完成" in text

@pytest.mark.smoke
def test_parse_counts():
    """解析样本：26 行里 25 行有效、1 行脏行。

    要求：
        records, dirty = parse_log(SAMPLE)
        assert len(records) == 25
        assert dirty == 1
        assert len(SAMPLE.splitlines()) == 26     ← 顺带把总行数也钉住
    再断言第 1 条记录的 level 是 'INFO'、module 是 'system'。
    """
    records, dirty = parse_log(SAMPLE)
    assert len(SAMPLE.splitlines()) == 26, f"样本文本应为 26 行，实际 {len(SAMPLE.splitlines())} 行"
    assert len(records) == 25, f"有效记录应为 25 条，实际 {len(records)} 条"
    assert dirty == 1, f"脏行应为 1 条，实际 {dirty} 条"
    assert records[0]["level"] == "INFO"
    assert records[0]["module"] == "system"
    


def test_parse_empty():
    """空文本 → 空列表 + 0 条脏行（边界用例）。

    要求：parse_log("") 返回 ([], 0)。
    注意：直接写 `assert parse_log("") == ([], 0)` 也能过，
    但更好的写法是拆开：records, dirty = parse_log("")，再分别断言。
    """
    records, dirty = parse_log("")
    assert records == []
    assert dirty == 0


def test_count_levels(records):
    """级别统计：INFO=15、WARN=4、ERROR=4、DEBUG=2。

    要求：先 parse_log(SAMPLE) 拿 records，再断言
        count_levels(records) == {"INFO": 15, "WARN": 4, "ERROR": 4, "DEBUG": 2}
    """
    actual = count_levels(records)
    expected = {"INFO": 15, "WARN": 4, "ERROR": 4, "DEBUG": 2}
    assert actual == expected, f"级别统计不符：期望 {expected}，实际 {actual}"



def test_time_span(records):
    """时间跨度：最早 08:00:01，最晚 08:20:05。

    要求：断言 time_span(records) == ("2026-11-24 08:00:01", "2026-11-24 08:20:05")
    """
    actual = time_span(records)
    expected = ("2026-11-24 08:00:01", "2026-11-24 08:20:05")
    assert actual == expected, f"时间跨度不符：期望 {expected}，实际 {actual}"


def test_module_messages(records):
    """模块+消息列表：25 项，第 1 项是 ('system', 'boot sequence started')。

    要求：
        pairs = module_messages(records)
        assert len(pairs) == 25
        assert pairs[0] == ("system", "boot sequence started")
    再补一条：第 12 项（下标 11）是 ('perception', 'lane detection timeout')
    """
    # records, _ = parse_log(SAMPLE)
    pairs = module_messages(records)
    assert len(pairs) == 25
    assert pairs[0] == ("system", "boot sequence started")
    assert pairs[11] == ("perception", "lane detection timeout")


def test_read_both_encoding_fail(tmp_path):
    """TC-28 / REQ-01：UTF-8 和 GBK 都解不开时，返回空串而不是抛异常。"""
    bad = tmp_path / "bad.log"
    bad.write_bytes(b"\xff\xfe\xfd\xff")

    assert read_text(str(bad)) == ""

def test_parse_skip_blank_lines():
    """TC-29 / REQ-02：文本里有空行，空行既不进 records，也不计入 dirty。"""
    text = SAMPLE.replace("\n", "\n\n")     # 每行后面插一个空行
    records, dirty = parse_log(text)

    assert len(records) == 25
    assert dirty == 1

def test_time_span_empty():
    """TC-30 / REQ-04：空记录列表返回 ("", "")。"""
    assert time_span([]) == ("", "")