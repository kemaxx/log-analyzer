from collections import Counter, defaultdict
from .parser import stream_lines, parse_line

# ==========================================
# 3. THE ANALYSIS LAYER (Aggregation)
# ==========================================
def analyze(filepath):
    """
    Single-pass analysis engine.
    Complexity: O(N) Time, O(U) Space (where U is unique errors/hours)
    """
    # Initialize Aggregators
    stats = {
        'total_lines': 0,
        'malformed_lines': 0,
        'error_count': 0,
        'warning_count': 0,
        'hourly_distribution': defaultdict(int), # Automatically handles new hours
        'top_errors': Counter()                  # Automatically handles counting
    }

    # The Loop - Runs once per line
    for line in stream_lines(filepath):
        stats['total_lines'] += 1
        
        parsed = parse_line(line)
        
        if parsed is None:
            stats['malformed_lines'] += 1
            continue

        # 1. Update Hourly Trend
        stats['hourly_distribution'][parsed['hour']] += 1

        # 2. Update Level Counts
        if parsed['level'] == 'ERROR':
            stats['error_count'] += 1
            stats['top_errors'][parsed['message']] += 1
            
        elif parsed['level'] == 'WARNING':
            stats['warning_count'] += 1

    return stats
