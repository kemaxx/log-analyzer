# tests/test_parser.py
import pytest
from unittest.mock import patch
from log_analyzer.parser import parse_line

def test_parse_valid_line():
    """Test parsing a valid log line."""
    line = "2026-02-08 14:23:45 ERROR Database timeout"
    result = parse_line(line)
    
    assert result is not None
    assert result['hour'] == '14'
    assert result['level'] == 'ERROR'
    assert result['message'] == 'Database timeout'

def test_parse_empty_line():
    """Test that empty lines return None."""
    result = parse_line("")
    assert result is None

def test_parse_malformed_line():
    """Test that malformed lines return None."""
    result = parse_line("Not a valid log line")
    assert result is None

def test_parse_line_with_long_message():
    """Test parsing lines with spaces in the message."""
    line = "2026-02-08 14:23:45 INFO User logged in from 192.168.1.1"
    result = parse_line(line)
    assert result['message'] == "User logged in from 192.168.1.1"
    

@pytest.fixture
def sample_log_lines():
    """Fixture providing sample log lines for testing."""
    return {
        'valid': "2026-02-08 14:23:45 ERROR Database timeout",
        'empty': "",
        'malformed': "Not a valid log line",
        'long_message': "2026-02-08 14:23:45 INFO User logged in from 192.168.1.1"
    }


def test_parse_valid_line(sample_log_lines):
    """Test using fixture."""
    result = parse_line(sample_log_lines['valid'])
    assert result['level'] == 'ERROR'


def test_parse_line_too_short():
    # Only 3 parts: Date, Time, Level. The message is completely missing!
    result = parse_line("2026-03-02 14:00:00 ERROR")
    assert result is None

def test_parse_line_triggers_exception():
    # We use the Bouncer to force the 'is_date' utility to violently explode
    with patch('log_analyzer.parser.is_date', side_effect=Exception("Boom!")):
        result = parse_line("2026-03-02 14:00:00 ERROR Database timeout")
        assert result is None