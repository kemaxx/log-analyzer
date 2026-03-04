import pytest
from unittest.mock import patch
from collections import Counter, defaultdict
from log_analyzer.cli import print_report

@pytest.fixture
def fake_stats():
    """A perfectly rigged stats dictionary to feed the printer."""
    return {
        'total_lines': 1000,
        'malformed_lines': 5,
        'error_count': 10,
        'warning_count': 20,
        'top_errors': Counter({'DB Timeout': 8, 'Auth Fail': 2}),
        'hourly_distribution': defaultdict(int, {'14': 500, '15': 500})
    }

def test_print_report_summary(fake_stats):
    """Test that the summary report prints without crashing."""
    with patch('builtins.print') as mock_print:
        print_report(fake_stats, 'summary')
        assert mock_print.called

def test_print_report_top_errors(fake_stats):
    """Test that the top-errors report prints without crashing."""
    with patch('builtins.print') as mock_print:
        print_report(fake_stats, 'top-errors')
        assert mock_print.called

def test_print_report_hourly_trend(fake_stats):
    """Test that the hourly-trend report prints without crashing."""
    with patch('builtins.print') as mock_print:
        print_report(fake_stats, 'hourly-trend')
        assert mock_print.called