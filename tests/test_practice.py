import pytest

from tools.log_parse import count_levels


@pytest.fixture
def levels(records):
    return count_levels(records)


def test_info_is_most(levels):
    assert levels["INFO"] > levels["WARN"]
    assert levels["INFO"] > levels["ERROR"]
    assert levels["INFO"] > levels["DEBUG"]

@pytest.mark.parametrize(
    "level, expected",
    [
        ("INFO", 15),
        ("WARN", 4),
        ("ERROR", 4),
        ("DEBUG", 2),
    ],
)

@pytest.mark.data
def test_level_count(levels, level, expected):
    assert levels[level] == expected