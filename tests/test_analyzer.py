import pytest
from unittest.mock import mock_open, patch
from log_analyzer.analyzer import analyze

def test_analyze_computes_correct_stats():
    """Test that the analyzer correctly aggregates a rigged log file."""
    
    # 1. The Setup: Our Rigged Data
    fake_logs = (
        "2026-03-02 14:00:00 ERROR Database connection failed\n"
        "2026-03-02 14:05:00 WARNING High memory usage\n"
        "Complete garbage line that should be malformed\n"
        "2026-03-02 15:00:00 ERROR Database connection failed\n" # Duplicate error!
    )
    
    # Hand the rigged data to the Stunt Double
    mock_file = mock_open(read_data=fake_logs)
    
    # 2. The Execution: Intercept the GM's request with the Bouncer
    with patch('builtins.open', mock_file):
        stats = analyze('fake.log')
        
    # 3. The Interrogation: Did the GM do the math right?
    assert stats['total_lines'] == 4
    assert stats['malformed_lines'] == 1
    assert stats['warning_count'] == 1
    assert stats['error_count'] == 2
    
    # Check the hourly distribution (Two logs in hour 14, one in hour 15)
    assert stats['hourly_distribution']['14'] == 2
    assert stats['hourly_distribution']['15'] == 1
    
    # Check if the Counter correctly grouped the duplicate error
    assert stats['top_errors']['Database connection failed'] == 2