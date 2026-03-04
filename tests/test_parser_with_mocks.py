# tests/test_parser_with_mocks.py
import pytest
from unittest.mock import mock_open, patch
from log_analyzer.parser import stream_lines

def test_stream_lines_yields_all_lines():
    """Test that stream_lines yields every line from the file."""
    fake_content = "line 1\nline 2\nline 3\n"
    mock_file = mock_open(read_data=fake_content)
    
    with patch('builtins.open', mock_file):
        lines = list(stream_lines('fake.log'))
    
    assert len(lines) == 3
    assert lines[0] == "line 1\n"

def test_stream_lines_opens_with_correct_encoding():
    """Test that stream_lines uses UTF-8 encoding."""
    mock_file = mock_open(read_data="test")
    
    with patch('builtins.open', mock_file):
        list(stream_lines('test.log'))
    
    # Verify open was called with UTF-8
    mock_file.assert_called_once_with('test.log', 'r', encoding='utf-8')

def test_stream_lines_raises_on_missing_file():
    """Test FileNotFoundError propagates."""
    with patch('builtins.open', side_effect=FileNotFoundError):
        with pytest.raises(FileNotFoundError):
            list(stream_lines('missing.log'))

def test_stream_lines_closes_file_safely():
    """Test that stream_lines uses a context manager to close the file."""
    # 1. The Setup
    mock_file = mock_open(read_data="line 1\nline 2\n")
    
    with patch('builtins.open', mock_file):
        # 2. Run the function normally
        list(stream_lines('safe.log'))
        
    # 3. The Interrogation: Check the Bouncer's clipboard!
    # Did the Assistant Manager walk into the VIP room?
    assert mock_file().__enter__.called
    
    # Did the Bouncer lock the door behind him when he finished?
    assert mock_file().__exit__.called