import pytest
from log_analyzer.utility import is_date, is_time, is_valid_level

@pytest.mark.parametrize("input_str,expected",[
    ("2026-02-08",True),
    ("02/08/2026",False),
    ("2026-13-45",False),
    ("banana",False),
])
def test_is_validate_date(input_str,expected):
    assert is_date(input_str) == expected


@pytest.mark.parametrize("input_str,expected",[
    ("14:01:01",True),
    ("66:03:03",False),
    ("66:03",False)

])
def test_is_valid_time(input_str,expected):
    assert is_time(input_str) == expected


@pytest.mark.parametrize("input_str,expected",[
    ("WARNING",True),
    ("INF",False),
    ("banana",False)

])
def test_is_valid_level(input_str,expected):
    assert is_valid_level(input_str)==expected