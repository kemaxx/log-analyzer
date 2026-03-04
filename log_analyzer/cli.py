# ==========================================
# 4. THE PRESENTATION LAYER (CLI)
# ==========================================
def print_report(stats, report_type, limit=10):
    print(f"--- Log Analysis Report: {report_type.upper()} ---")
    print(f"Total Lines Processed: {stats['total_lines']:,}")
    print(f"Malformed Lines:       {stats['malformed_lines']:,}")
    print("-" * 40)

    if report_type == 'summary':
        print(f"Errors:   {stats['error_count']:,}")
        print(f"Warnings: {stats['warning_count']:,}")
    
    elif report_type == 'top-errors':
        print(f"Top {limit} Errors:")
        # Counter.most_common is O(N log k) - very fast
        for msg, count in stats['top_errors'].most_common(limit):
            print(f"[{count:5d}] {msg}")

    elif report_type == 'hourly-trend':
        print("Hourly Distribution:")
        # Sort by hour (00-23) for display
        for hour in sorted(stats['hourly_distribution'].keys()):
            count = stats['hourly_distribution'][hour]
            bar = "#" * (count // 100) # Simple visual bar
            print(f"{hour}:00 | {count:5d} | {bar}")